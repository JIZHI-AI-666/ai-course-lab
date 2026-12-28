"""由课程 W15 Streamlit 入口扩展。"""
import base64
import os
import streamlit as st
import streamlit.components.v1 as components
from studio import ROOT, W14, PLAN, prepare, advance, words, export, weekend
from planner_agent import SafetyError
import classroom as room
import reading as rd

st.set_page_config(page_title='华文智伴 · 教师工作台', layout='wide', page_icon='📖')
st.markdown('''<style>
[data-testid=stAppViewContainer]{background:#f7f7f1;color:#193c39}
[data-testid=stHeader]{background:transparent;height:2rem}
.block-container{max-width:1220px;padding:2.8rem 2rem 4rem}
[data-testid=stVerticalBlockBorderWrapper]{background:white;border-radius:18px}
[data-testid=stSidebar]{background:#e6efe9}
h1,h2,h3{letter-spacing:.01em;color:#133e3a}
.stButton button[kind=primary]{background:#126358;border-color:#126358}
.banner{background:#103f3c;padding:24px 32px;border-radius:18px;color:#f6efdc;margin-bottom:6px}
.banner b{font-size:31px}.banner span{font-size:13px;color:#a7daca;letter-spacing:2px}
.banner p{margin:6px 0 0;color:#e3eee5}
</style>''',unsafe_allow_html=True)
ss = st.session_state
title,text,custom,level,goal,page,code = room.settings()
summary,rows=words(title,level,text if custom else None)
options=list(dict.fromkeys([r[0] for r in rows]+[w for w,_ in rd.candidates(text)]))
defaults=[r[0] for r in rows if r[-1]=='预教'] or options[:3]

def banner(name, detail):
    st.markdown(f'<div class="banner"><span>华文智伴　 /　 HSK {level}　 /　 {page}</span><br><b>{name}</b><p>{detail}</p></div>',unsafe_allow_html=True)

def show_step(state):
    try:
        advance(state)
    except SafetyError:
        st.error('输出触发安全检查，已停止。')
        st.stop()
    except Exception:
        st.error('生成失败。检查本机 Ollama 与模型，或云端权限和网络。可切换离线示范，系统不会自动提交到另一端。')
        st.stop()

if page=='教材管理':
    banner('我的教材','用课堂短文建立新课，选定重点词，再生成练习。')
    room.materials()
elif page=='备课设计':
    prefs=ss.setdefault('preferences',{}).setdefault((code,level),{})
    times=[30,45,60,90]
    minutes=st.sidebar.selectbox('课时（分钟）',times,index=times.index(prefs.get('minutes',45)),key='duration'+code+str(level))
    banner(f'《{title}》 · {minutes} 分钟','从教材找依据，确定预教词，再安排课堂活动与出口练习。')
    left,right = st.columns([1.05,1.55],gap='large')
    with left, st.container(border=True):
        st.subheader('备课设置')
        engines=['本地优先','离线示范']+([] if custom else ['云端优先'])
        engine=st.radio('引擎',engines,index=engines.index(prefs.get('engine','离线示范')),horizontal=True,key='engine'+code+str(level))
        terms=st.multiselect('本课重点词 · 可增减',options,default=prefs.get('terms',defaults[:6]),max_selections=6,
                             key=f'vocab{code}{level}')
        st.caption('候选含分词结果，未收录词不标级。清空后按词频推荐。')
        rag=st.checkbox('启用知识库（RAG）',prefs.get('rag',True),key='rag'+code+str(level))
        auto=st.checkbox('自动执行四步',prefs.get('auto',True),key='auto'+code+str(level))
        prefs.update(engine=engine,minutes=minutes,terms=terms,rag=rag,auto=auto)
        if engine=='云端优先':
            st.warning('发送课名、词语和选中的课程资料至 DeepSeek，可能计费。')
        elif engine=='离线示范':
            st.caption('按内置教案规则组装，不调用模型。')
        else:
            st.caption('本机 Ollama · qwen2.5:1.5b　无需云端密钥')
        run=st.button('生成备课方案',type='primary',width='stretch')
        st.divider()
        st.markdown('**教师导入课文**' if custom else '**课堂短文 · 教学改写**')
        st.text(text)
        st.caption(summary+' 仅统计课程词表命中项，不能推断全文难度。' if custom else summary)
    with right:
        signature=(code,level,engine,rag,auto,goal,minutes,tuple(terms))
        if run:
            ss.pop('plan',None)
            try:
                ss.plan=prepare(title,level,rag,engine,custom,goal,minutes,terms)
            except SafetyError:
                st.error('资料触发安全检查，已停止。')
                st.stop()
            ss.settings=signature
            ss.pop("revision",None)
            ss.pop("final_text",None)
            if auto:
                with st.spinner('正在备课，请稍候…'):
                    for _ in PLAN:
                        show_step(ss.plan)
        if 'plan' not in ss or ss.settings!=signature:
            st.subheader('本课流程')
            for i,(h,detail) in enumerate(zip(PLAN,['对照课程词表，设计导入问题','确定可观察的学习成果','按课时分配教学活动','列出题干和参考答案']),1):
                with st.container(border=True):
                    st.markdown(f'**0{i}　{h}**')
                    st.caption(detail)
        else:
            state=ss.plan
            st.subheader('教案草稿 · 需教师复核')
            if state['refs']:
                with st.expander(f"查看检索依据 · {len(state['refs'])} 段"):
                    for ref in state['refs']:
                        st.text(ref)
            else:
                st.caption('知识库已关闭，导入不引用检索片段。')
            n=len(state['steps'])
            if not auto and n<4 and st.button('确认并执行 · '+PLAN[n]):
                show_step(state)
                st.rerun()
            for i,out in enumerate(state['steps']):
                st.markdown(f'**0{i+1}　{PLAN[i]}**')
                st.text(out)
            if len(state['steps'])==4:
                with st.expander('教师修订 · 下载前可编辑全文'):
                    with st.form('revision_form'):
                        revision=st.text_area('可编辑教案',export(state),key='revision',height=370)
                        if st.form_submit_button('应用修订'):
                            if revision.strip():
                                ss.final_text=revision
                            else:
                                st.warning('内容为空，已保留上一版。')
                if 'final_text' in ss:
                    st.success('已应用修订，下载将使用修订版。')
                sheet=title+' · '+goal+'\n\n'+text+'\n\n'+'\n\n'.join(f'{i}. {q}\n答：__________________' for i,q in enumerate(state['questions'],1))
                st.download_button('下载学生练习单（不含答案）',sheet,title+'-练习单.txt','text/plain')
                st.download_button('下载教案 Markdown',ss.get('final_text',export(state)),title+'-教案.md','text/markdown')
elif page=='词汇与注音':
    banner(title,'调整左侧 HSK 等级，比较哪些词需要预教。')

    st.text(text)
    st.info(summary)
    if rows: st.table([dict(词语=w,拼音=p,释义=d,级别=l,建议=a) for w,p,d,l,a in rows])
    st.caption('W9 难度工具 · W3 课程词表 · pypinyin。专名和多音字请教师校读。')
    from studio import lookup
    import asyncio
    other=[(w,n) for w,n in rd.candidates(text) if w not in {r[0] for r in rows}]
    if other:
        from pypinyin import lazy_pinyin, Style
        with st.expander('未标级候选词 · 词频与注音',expanded=not bool(rows)):
            st.table([dict(词语=w,拼音=' '.join(lazy_pinyin(w,style=Style.TONE)),文中次数=n) for w,n in other])
    if not options:
        st.info('未找到可自动提取的词，请教师人工选词。')
        st.stop()
    term=st.selectbox('通过 W10 MCP 复查词级',options)
    if st.button('查询词级'):
        try:
            st.success('MCP · '+asyncio.run(lookup(term)))
        except Exception:
            st.warning('MCP 服务不可用，请核对依赖。上表使用同一份本地课程词表。')
elif page=='复述诊断':
    banner(f'{title} · {goal}','先看表达形式，再核对原文。根据反馈改写，比较两次复述。')
    room.practice(title,text,goal,level,code,custom)
elif page=='学习记录':
    banner('学习记录','保留每次复述与教师批注，供下一轮教学使用。')
    room.progress(title,goal,level,code)
elif page=='成语接龙':
    banner('愚公移山 · 成语接龙','固定拓展课。用上一个成语的尾字开头，试试“山高水长”。')
    game=ROOT/'week13_小游戏'
    html=(game/'subject_game.html').read_text()
    for f in (game/'assets').glob('*.svg'):
        html=html.replace('assets/'+f.name,'data:image/svg+xml;base64,'+base64.b64encode(f.read_bytes()).decode())
    components.html(html,height=780,scrolling=True)
else:
    banner('周末计划 · 看图复述','固定拓展课。先看图说一遍，再听示例，注意“再”和“在”的区别。')
    a,b=st.columns(2)
    with a:
        st.image(str(W14/'data/pic1.jpg'),width='stretch')
        st.audio((W14/'data/student_speech.wav').read_bytes(),format='audio/wav')
        with st.expander('看图写话与评分要点 · 已存示例'):
            import json
            st.write(json.loads((W14/'evidence/cloud.json').read_text())['task'])
    with b:
        st.subheader('口语练习')
        st.caption('千问单密钥实测存档 · 本次展示不调用云端')
        st.write(weekend['raw'])
        with st.expander('模型点评与教师复核'):
            st.write(weekend['feedback'])
            st.info('保留按时间串联的结构。三个地点不同符合题意，无需按场所分类。')
        with st.expander('易混词回听 · 离线可用'):
            from lesson import review
            import io, wave, json
            saved=json.loads((W14/'evidence/asr.json').read_text(encoding='utf-8'))
            st.caption('Vosk 示例转写与时间戳已存档。现场计算拼音，按词切出前后各 0.45 秒。')
            st.text(saved['raw'])
            with wave.open(str(W14/'data/student_speech.wav')) as src:
                rate=src.getframerate()
                hits=[w for w in saved['words'] if w['word'] in ('在','教师')]
                for card,w in zip(review(saved['raw']),hits):
                    st.write(card)
                    start=max(0,int((w['start']-.45)*rate))
                    src.setpos(start)
                    out=io.BytesIO()
                    with wave.open(out,'wb') as dst:
                        dst.setparams(src.getparams())
                        dst.writeframes(src.readframes(int((w['end']+.45)*rate)-start))
                    st.audio(out.getvalue(),format='audio/wav')
            st.caption('“在”和“再”需看先后关系。“教师”和“教室”请听声调，再看地点。保留原转写，交由教师判断。')
        st.markdown('**实时转写与打断**')
        st.write('启动本机语音页后，点击识别示例或开启麦克风。结束时关闭麦克风。')
        @st.cache_resource
        def start_voice():
            import importlib.util,threading
            os.environ.setdefault('VOSK_MODEL',str(W14/'vosk-model-small-cn-0.22'))
            spec=importlib.util.spec_from_file_location('voice_server',W14/'app.py')
            voice=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(voice)
            voice.model()
            server=voice.ThreadingHTTPServer(('127.0.0.1',0),voice.Handler)
            threading.Thread(target=server.serve_forever,daemon=True).start()
            return server.server_port
        if st.button('启动本机语音页',type='primary'):
            try:
                ss.voice=start_voice()
            except Exception:
                st.warning('请按 README 安装 Vosk 及中文模型。上方合成音与转写仍可使用。')
        if ss.get('voice'):
            st.link_button('进入口语练习 ↗',f'http://127.0.0.1:{ss.voice}')
