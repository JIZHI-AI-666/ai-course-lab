"""会话级教学工作区。教师自带的课文、学生复述与批注不写入磁盘。"""
import hashlib
import io
import wave
import streamlit as st
import reading as rd
from studio import LESSONS, check_injection, LocalEngine, pick_emotion, ROOT
from subject_tutor import SafetyError


def settings():
    ss=st.session_state
    ss.setdefault('courses',{})
    ss.setdefault('history',{})
    ss.setdefault('epoch',0)
    with st.sidebar:
        st.markdown('### 华文智伴　·　2.0')
        st.caption('国际中文教学　/　教师工作台')
        name=st.selectbox('当前教材',list(LESSONS)+list(ss.courses),key='current')
        custom=ss.courses.get(name)
        text=custom['text'] if custom else LESSONS[name][0]
        code=hashlib.sha256((name+text).encode()).hexdigest()[:16]
        level=st.select_slider('学习者等级',options=[3,4,5],value=4)
        goal=st.selectbox('本课目标',list(rd.GOALS),index=int(name=='周末计划'),key='goal'+code)
        st.divider()
        page=st.radio('教学环节',['备课设计','教材管理','词汇与注音','复述诊断','学习记录','看图与口语','成语接龙'],key='module')
        st.caption('教材与复述保存在当前会话。刷新前请下载需要保留的内容。')
        from board import Screen, interfaces
        with st.expander('课堂投屏 · 只读同步'):
            screen=ss.get('screen')
            if screen and screen.active():
                st.caption('仅向可信设备分享下方临时链接。关闭网页不会立即停用，离开前请结束投屏。')
                st.code(screen.url, language=None)
                if st.button('结束投屏'):
                    screen.stop()
                    ss.pop('screen',None)
                    st.rerun()
            else:
                st.caption('仅同步轮次和诊断标签。默认限本机，15 分钟后失效。局域网使用明文 HTTP，只在可信网络展示匿名练习。')
                host=st.text_input('本机 IPv4 地址',value='127.0.0.1')
                choices=interfaces()[1:]
                if choices:
                    st.caption('可用的局域网地址：'+'、'.join(choices))
                if st.button('开启只读投屏'):
                    try:
                        ss.screen=Screen(host.strip())
                        st.rerun()
                    except (ValueError,OSError):
                        st.error('请填写本机的私有 IPv4 地址或 127.0.0.1。')
        if st.button('清空本次课堂数据'):
            if ss.get('screen'):
                ss.screen.stop()
            epoch=ss.epoch+1
            ss.clear()
            ss.epoch=epoch
            st.rerun()
    if ss.get('screen'):
        group=f'{ss.epoch}-{code}-{goal}-{level}'
        ss.screen.update(group,ss.history.get(group,[]))
    return name,text,custom,level,goal,page,code


def materials():
    ss=st.session_state
    st.subheader('添加自己的课文')
    st.caption('仅使用已授权、已脱敏的材料。导入后可在侧栏切换，不发送给云端。')
    epoch=ss.epoch
    uploaded=st.file_uploader('导入 TXT 或 DOCX，也可直接粘贴下方正文（2 MB 以内）',
                              type=['txt','docx'],key=f'file{epoch}')
    raw=rd.SAMPLE
    if uploaded:
        try:
            raw=rd.read_upload(uploaded.name,uploaded.getvalue())
        except ValueError:
            st.error('读取失败，请使用 UTF-8 TXT 或未加密的 DOCX，或改用粘贴。')
            return
    token=hashlib.sha256(raw.encode()).hexdigest()[:10]+str(epoch)
    name=st.text_input('新课名','守株待兔' if not uploaded else '',key='name'+token,max_chars=32)
    body=st.text_area('可编辑正文 · 默认示例为自编改写',raw,height=190,key='body'+token,max_chars=5000)
    def add():
        try:
            data=rd.course(name,body,check_injection)
            if data['name'] in set(LESSONS)|set(ss.courses):
                raise ValueError('已有同名课程，请换一个课名。')
            ss.courses[data['name']]=data
            ss.current=data['name']
            ss.module='备课设计'
        except ValueError as e:
            ss.import_error=str(e)
    st.button('添加并开始备课',type='primary',on_click=add)
    if 'import_error' in ss:
        st.error(ss.pop('import_error'))


def transcribe(data):
    from lesson import recognize
    with wave.open(io.BytesIO(data)) as w:
        if w.getnchannels()!=1 or w.getsampwidth()!=2 or w.getnframes()>60*w.getframerate():
            raise ValueError
        return recognize(w.readframes(w.getnframes()),w.getframerate())['raw']


def practice(title,text,goal,level,code,custom):
    ss=st.session_state
    key=f'{ss.epoch}-{code}-{goal}-{level}'
    records=ss.history.setdefault(key,[])
    a,b=st.columns([1,1.25],gap='large')
    with a:
        st.subheader('对照课文')
        st.text(text)
        st.caption('目标句式　'+'……'.join(rd.GOALS[goal])+'……')
        if records:
            st.caption('最近提交')
            st.text(records[-1]['essay'])
    with b:
        default='' if custom else ('因为大山没有挡路，所以愚公决定移山。' if title=='愚公移山'
                                   else '我先去图书馆看书，最后去教室练习书法。')
        st.subheader('修改后再试' if records else '第一次复述')
        with st.expander('用麦克风复述 · 仅限本机识别'):
            audio=st.audio_input('录音不超过 60 秒，转写后请先核对再提交',key='mic'+key)
            if audio and st.button('转成文字'):
                try:
                    result=transcribe(audio.getvalue())
                    if not result:
                        raise ValueError
                    ss['work'+key]=result
                except Exception:
                    st.warning('请确认 Vosk 和中文模型已安装、录音清晰且未超时。可直接输入文字。')
        essay=st.text_area('复述内容 · 请勿填写身份信息',records[-1]['essay'] if records else default,
                           height=120,max_chars=600,key='work'+key)
        if st.button('提交复测' if records else '检查复述',type='primary'):
            try:
                if records and records[-1]['essay']==essay.strip():
                    raise ValueError('请修改复述后再提交，重复内容不会计入复测。')
                r=rd.assess(essay,text,goal,check_injection)
                records.append(r)
                st.rerun()
            except ValueError as e:
                st.warning(str(e))
    if not records:
        return
    r=records[-1]
    st.divider()
    st.subheader(f'第 {len(records)} 次反馈')
    if essay.strip()!=r['essay']:
        st.caption('下方仍为上次提交的反馈，修改后请点击提交复测。')
    mood='纠错' if r['fact']=='否定含义待核' else pick_emotion(r['essay'])
    face={'鼓励':'encourage','讲解':'explain','纠错':'correct'}[mood]
    icon,form,fact=st.columns([.35,1.5,2])
    icon.image(str(ROOT/f'week13_小游戏/assets/face_{face}.svg'),width=70)
    form.markdown('**句式　·　'+r['form']+'**')
    form.write(r['advice'])
    fact.markdown('**原意　·　'+r['fact']+'**')
    fact.text(r['reason'])
    fact.text(f"原文第 {r['index']} 句　"+r['quote'])
    st.info('下一步　'+r['task'])
    if len(records)>1:
        prev=records[-2]
        st.write(f"上次 → 本次　　{prev['form']} → {r['form']}　｜　{prev['fact']} → {r['fact']}")
    st.caption('提示基于词面对应、局部否定及原句因果分句互换，不能自动判定理解正确。模型追问为可选的本地建议。')
    if r['fact']=='因果顺序待核':
        st.text('原文　'+r['quote']+'\n复述　'+r['essay'])
    elif r['fact']=='否定含义待核':
        st.markdown('**针对性练习　·　找出改变原意的词**')
        st.text('原文　'+r['quote']+'\n复述　'+r['essay'])
        st.write('如果删去否定词，哪一处意思会变化？依据原文决定保留还是删除，再提交复测。')
    elif r['fact']=='找到相关原句' and st.button('请本地模型追问'):
        try:
            with st.spinner('在本机核对材料…'):
                r['review']=rd.model_review(r['essay'],text,goal,LocalEngine('qwen2.5:1.5b','http://127.0.0.1:11434'),check_injection)
        except Exception:
            st.warning('本地模型未就绪或引文校验失败，已保留规则反馈，请教师核实。')
    if 'review' in r:
        for label,k in [('引文','quote'),('建议追问','question')]:
            st.text(label+'　'+r['review'][k])
    with st.form('comment'+key+str(len(records))):
        note=st.text_input('教师复核意见',r.get('comment',''),max_chars=180)
        if st.form_submit_button('保存教师意见'):
            r['comment']=note
            st.success('已写入本次学习记录。')


def progress(title,goal,level,code):
    ss=st.session_state
    rows=ss.history.get(f'{ss.epoch}-{code}-{goal}-{level}',[])
    st.caption(f'{title}　/　HSK {level}　/　{goal}　·　当前会话，按课文、等级与目标分开记录')
    if not rows:
        st.info('暂无记录。请到「复述诊断」提交第一版。')
        return
    st.table([{'轮次':i,'句式检查':r['form'],'原文核对':r['fact'],'教师意见':r.get('comment') or '待复核'}
              for i,r in enumerate(rows,1)])
    st.subheader('首稿与最新稿' if len(rows)>1 else '首稿')
    if len(rows)>1:
        st.caption('提示变化只反映本次文本差异。是否掌握需要教师核实。')
    for c,r in zip(st.columns(2),[rows[0],rows[-1]] if len(rows)>1 else rows):
        c.text(r['essay'])
        c.text(r['task'])
    st.download_button('下载本课学习记录',rd.report(title,goal,rows),title+f'-HSK{level}-复述记录.txt','text/plain')
