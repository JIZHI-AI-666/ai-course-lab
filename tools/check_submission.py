"""无网络检查前七周交付文件、链接、日志与实验结构；不能替代教师评分。"""
import csv
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT=Path(__file__).resolve().parents[1]

# 需要按文本读取的后缀；其余（png/jpg 等）只校验存在与非空。
TEXT_SUFFIXES={'.md','.txt','.py','.json','.csv','.html','.sh','.cjs','.diff','.bat','.example',''}

def main():
    manifest=json.loads((ROOT/'submission_manifest.json').read_text(encoding='utf-8'))
    errors=[]
    checks=0
    def check(condition,message):
        nonlocal checks
        checks+=1
        if not condition:errors.append(message)

    for name in manifest['required_files']:
        p=ROOT/name
        check(p.is_file() and p.stat().st_size>0,'缺少或空文件：'+name)
        if not p.is_file():continue
        # 二进制证据（截图等）只校验存在与非空，密钥扫描只对文本生效。
        if p.suffix.lower() in TEXT_SUFFIXES:
            content=p.read_text(encoding='utf-8')
            # 公开模型名 vosk-model-small-cn-0.22 含 sk- 子串，只排除该完整名称。
            scanned = re.sub(r'\bvosk-model-small-cn-0\.22\b', '', content)
            check(not re.search(r'sk-[A-Za-z0-9_-]{16,}|Bearer\s+[A-Za-z0-9_-]{24,}',scanned),'疑似密钥：'+name)
            if p.suffix=='.md':
                # 仅检查正文中的标准 Markdown 链接，跳过代码块和外部链接。
                prose=re.sub(r'```.*?```','',content,flags=re.S)
                for target in re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)',prose):
                    if re.match(r'^[a-zA-Z]+:',target) or target.startswith('#'):continue
                    target=unquote(target.split('#')[0])
                    check((p.parent/target).exists(),f'失效链接：{name} -> {target}')
    for left,right in manifest['identical_copies']:
        check((ROOT/left).read_bytes()==(ROOT/right).read_bytes(),f'副本不一致：{left} / {right}')

    prompts=['出题','教案扩展','生词筛查','作文批改','课堂活动','语法讲练','留学课业诊断']
    for name in prompts:
        s=(ROOT/'week02_提示词/prompt-library'/f'{name}.md').read_text(encoding='utf-8')
        check(all(t in s for t in ['【角色】','【任务】','【要求】','【示例】','适用说明','最佳示例']),f'提示词结构不全：{name}')
    iterations=json.loads((ROOT/'week02_提示词/prompt-library/evidence/iteration_20261026.json').read_text(encoding='utf-8'))['rounds']
    check([r['round'] for r in iterations]==['R0','R1','R2','R3'],'迭代轮次不足')
    for row in iterations:
        check(bool(row['request']['messages'][0]['content']) and bool(row['response']['choices'][0]['message']['content']),'缺少迭代原始输入输出')
        check(row['response']['choices'][0]['finish_reason']=='stop','迭代回答被截断')

    with (ROOT/'week03_Python/data/生词表.csv').open(encoding='utf-8-sig',newline='') as f:words=list(csv.DictReader(f))
    selected=[w['词汇'] for w in words if w['HSK等级']=='4']
    check(len(words)==13 and len(selected)==4,'词表计数变化，请复核记录')
    exercise=(ROOT/'week03_Python/练习.txt').read_text(encoding='utf-8')
    check(all(w in exercise for w in selected),'练习未覆盖全部目标词')
    record=(ROOT/'week03_Python/AI辅助编程实录.md').read_text(encoding='utf-8')
    check(all(t in record for t in ['## 1.','## 2.','## 3.','## 4.','```python','原因']),'编程实录四段不全')
    log=(ROOT/'week04_API/chat_log.txt').read_text(encoding='utf-8')
    check(all(f'三题批量 {n}' in log for n in [1,2,3]),'缺少三题问答日志')
    check(log.count('\nQ: ')>=3 and log.count('\nA: ')>=3,'问答正文不全')
    for params in ['temperature=0.0','temperature=1.5','max_tokens=15','max_tokens=800']:
        check(params in log,'缺少参数实验：'+params)
    counts=[tuple(map(int,m)) for m in re.findall(r'prompt=(\d+), completion=(\d+), total=(\d+)',log)]
    check(len(counts)==9 and all(a+b==c for a,b,c in counts),'日志用量不一致')

    w5=ROOT/'week05_本地部署'
    questions=json.loads((w5/'questions.json').read_text(encoding='utf-8'))
    expected={q['id']:q['prompt'] for q in questions}
    check(len(expected)>=5,'W5不足五题')
    for file in ['local_qwen2.5_0.5b.json','local_qwen2.5_1.5b.json','cloud_deepseek-chat.json']:
        data=json.loads((w5/'results'/file).read_text(encoding='utf-8'))
        rows=data['questions']
        check({q['id']:q['prompt'] for q in rows}==expected,'不同模型题目不一致：'+file)
        check(all(q['answer'] and q['elapsed_seconds']>0 for q in rows),'回答或耗时缺失：'+file)
    w7=ROOT/'week07_RAG'
    evidence=json.loads((w7/'evidence/experiment_20261102.json').read_text(encoding='utf-8'))
    check(len(evidence['questions'])>=5,'W7对照不足五组')
    for row in evidence['questions']:
        check(set(row['runs'])=={'bare_local','bare_api','rag_local','rag_api'},'W7四路实验缺项：'+row['id'])
        for mode,run in row['runs'].items():
            check(bool(run['answer']) and run['elapsed_seconds']>0,'W7缺少实际回答或耗时')
            check(run['actual_engine']==('api' if mode.endswith('api') else 'local'),'W7实际引擎与对比标签不符')
            if mode.startswith('rag'):
                check(bool(run['sources']) and all(s['text'] and s['chunk_id'] for s in run['sources']),'W7缺少完整检索依据')
    check('chroma_db/' in (ROOT/'.gitignore').read_text(),'W7数据库未忽略')
    check('.env' in (ROOT/'.gitignore').read_text(encoding='utf-8'),'未忽略.env')
    # W12 低代码平台试跑：讲义要求机器人、提示词、课文知识库、一次作文试跑与截图。
    w12=ROOT/'week12_低代码'
    prompt_src=(w12/'system_prompt.md').read_text(encoding='utf-8')
    teacher_part=prompt_src.split('# 选型反思模板')[0]
    check(all(k in teacher_part for k in ['优点','问题','修改建议','需教师复核','HSK3']),
          'W12 系统提示词缺少工作流或约束')
    check('# 选型反思模板' in prompt_src,'W12 system_prompt.md 缺选型反思模板')
    reply=(w12/'evidence'/'试跑回复_作文反馈.txt').read_text(encoding='utf-8')
    for seg in ['优点','问题','修改建议']:
        check(seg in reply,f'W12 试跑回复缺「{seg}」段')
    check('需教师复核' in reply,'W12 试跑回复未标注需教师复核')
    check('《愚公移山》' in reply or '愚公移山' in reply,'W12 试跑回复未引用课文例句')
    for shot in ['试跑截图_01_输入与优点.png','试跑截图_02_作文输入原文.png']:
        check((w12/'evidence'/shot).is_file(),'W12 缺试跑截图：'+shot)
    record=(w12/'试跑记录.md').read_text(encoding='utf-8')
    check('7713865743628501028' in record,'W12 试跑记录缺智能体 ID')
    check('7644423373338837035' in record,'W12 试跑记录缺知识库 ID')
    reflect=(w12/'选型反思.md').read_text(encoding='utf-8')
    check(all(k in reflect for k in ['灵活性','可控性','上手速度']),'W12 选型反思缺三维评分')
    check('我选' in reflect,'W12 选型反思缺「我选 X，因为」结论句')
    # 讲义判分硬线：不得以「免费」「名气大」单独作为选择理由；须回应平台停服/迁移。
    check('停服' in reflect or '归档' in reflect,'W12 选型反思未回应平台维护状态')
    check('迁移' in reflect,'W12 选型反思未回应停服后的迁移方案')
    # 阶段项目二可演示：代码版三段式 + 课文例句 + 需教师复核 + 情绪标签
    tutor=(w12/'subject_tutor.py').read_text(encoding='utf-8')
    for fn in ('normalize_sections','dedupe_repeat','ensure_three_sections','ensure_examples','ensure_review_tag','pick_emotion'):
        check(f'def {fn}(' in tutor,f'W12 智能体缺后处理函数 {fn}')
    # 复读有两种形态：段落级与段内句子级；后者段标题只出现一次，只有去句子级才挡得住。
    check('def _dedupe_sentences(' in tutor,'W12 智能体缺段内句子级去重')
    check('def _fix_truncated_tail(' in tutor,'W12 智能体缺截断半句修复')
    check('重试记录' in tutor,'W12 智能体缺重试机制记录')
    check("SECTION_ORDER = ('优点', '问题', '修改建议')" in tutor,'W12 智能体未把三段标题写死')
    check("'需教师复核'" in tutor or '【需教师复核】' in tutor,'W12 智能体未要求需教师复核标注')
    log=(w12/'evidence'/'代码版运行日志_三篇作文.txt').read_text(encoding='utf-8')
    for seg in ('优点','问题','修改建议'):
        check(seg in log,f'W12 代码版运行日志缺「{seg}」段')
    check(log.count('情绪：')>=3,'W12 代码版运行日志情绪标签不足三次')
    for emo in ('鼓励','讲解','纠错'):
        check(f'情绪：{emo}' in log,f'W12 代码版未触发情绪标签 {emo}')
    # 讲义要求「三类标签各触发一次截图」——三类独立截图必须都在。
    for num,emo in (('01','鼓励'),('02','讲解'),('03','纠错')):
        shot=w12/'evidence'/f'情绪标签截图_{num}_{emo}.png'
        check(shot.is_file(),f'W12 缺情绪标签独立截图：{emo}')
        check(shot.is_file() and shot.stat().st_size>10000,f'W12 情绪标签截图过小：{emo}')
    emo_doc=(w12/'情绪标签映射.md').read_text(encoding='utf-8')
    for emo in ('鼓励','讲解','纠错'):
        check(f'情绪标签截图_' in emo_doc and f'_{emo}.png' in emo_doc,
              f'W12 情绪标签映射未引用 {emo} 截图')
    check('需教师复核' in log,'W12 代码版运行日志缺需教师复核标注')
    check('课文例句' in log,'W12 代码版运行日志缺课文例句')
    # 每篇作文必须三段齐全——复读吃满 token 会把后两段整个吃掉，光看总数会漏。
    for block in log.split('=' * 60):
        if '情绪：' not in block:
            continue
        for seg in ('优点','问题','修改建议'):
            check(re.search(rf'(?m)^{seg}\s*$', block) is not None,
                  f'W12 代码版有作文缺「{seg}」段（复读或截断所致）')
    # 单行过长 = 复读残留（正常反馈单句不超过 300 字）
    longest=max((len(l) for l in log.split('\n')), default=0)
    check(longest<600, f'W12 代码版运行日志存在超长行（{longest} 字符），疑似复读未清除')
    inject=(w12/'evidence'/'防注入实测.txt').read_text(encoding='utf-8')
    check('安全报警' in inject,'W12 防注入实测未出现安全报警')
    check('已删除' in inject,'W12 防注入实测未验证注入样本')
    # 作业 3：W13 预习试玩记录 + 源码判定逻辑
    game=(w12/'W13试玩记录.md').read_text(encoding='utf-8')
    check('w[0] === last' in game,'W13 试玩记录未说明接龙成功判定条件')
    for shot in ['W13试玩截图_01_初始状态.png','W13试玩截图_05_最终得分.png']:
        check((w12/'evidence'/shot).is_file(),'W13 缺试玩截图：'+shot)
    # 作业 4：开源贡献 C2
    contrib=(w12/'开源贡献记录.md').read_text(encoding='utf-8')
    check('smolagents' in contrib,'W12 开源贡献记录未指明目标仓库')
    check('smolagents/issues' in contrib or 'issues/' in contrib,'W12 开源贡献记录缺 issue 链接')
    check((w12/'repro_openai_local_no_key.py').is_file(),'W12 缺开源贡献复现脚本')

    # ===== W13 实验4 / L1 形象 / M2 边界 / W14 预习 / 开源改造 =====
    w13=ROOT/'week13_小游戏'
    game_html=(w13/'subject_game.html').read_text(encoding='utf-8')
    check('w[0] === last' in game_html,'W13 接龙核心判定被改动')
    for gate in ['请输入一个成语','成语一般为 4 个字，请检查','这个成语已经用过啦','首字应为']:
        check(gate in game_html,f'W13 四道判定闸缺：{gate}')
    check('face_onerror' in game_html and 'simulateDegrade' in game_html,'W13 缺降级与恢复逻辑')
    check('pick_emotion' in game_html and 'EMOTION_MAP' in game_html,'W13 缺情绪标签映射')
    check('fetch(' not in game_html and 'XMLHttpRequest' not in game_html,'W13 单文件引入了联网请求')
    for tag in ['assets/face_encourage.svg','assets/face_explain.svg','assets/face_correct.svg']:
        check(tag in game_html,f'W13 未引用形象素材：{tag}')
    walk=(w13/'走读笔记_54行源码.md').read_text(encoding='utf-8')
    for seg in ['HTML 结构','CSS 样式','JS 逻辑','w[0] === last']:
        check(seg in walk,f'W13 走读笔记缺三段定位或核心判定：{seg}')
    mods=(w13/'手工修改说明.md').read_text(encoding='utf-8')
    for seg in ['结构段','样式段','逻辑段','判定段']:
        check(seg in mods,f'W13 手工修改说明未覆盖：{seg}')
    iters=(w13/'迭代记录_三轮.md').read_text(encoding='utf-8')
    for r in ['第 1 轮','第 2 轮','第 3 轮','目标','改动','结果']:
        check(r in iters,f'W13 迭代记录缺三要素或轮次：{r}')
    for v in ['v1_基线_教师骨架.html','v2_迭代一_能玩.html','v3_迭代二_反馈感.html']:
        check((w13/'versions'/v).is_file(),'W13 缺迭代版本：'+v)
    check(len((w13/'versions'/'v1_基线_教师骨架.html').read_text(encoding='utf-8').splitlines())==54,
          'W13 v1 基线不是 54 行原文')
    shot_names=['01_初始状态','02_空输入判定','03_短词判定','04_首字错误_纠错表情',
                '05_接对一次_讲解表情','06_重复成语被拦','07_情绪标签_鼓励表情',
                '08_连击计分','09_降级演示_L0纯文本气泡','10_降级恢复_L1形象']
    for s in shot_names:
        shot=w13/'evidence'/f'W13_截图_{s}.png'
        check(shot.is_file() and shot.stat().st_size>10000,f'W13 证据截图缺失或过小：{s}')
    m2=(w13/'M2_形象驱动服务边界.md').read_text(encoding='utf-8')
    for k in ['输入','输出','降级','L0','纯文本气泡']:
        check(k in m2,f'W13 M2 服务边界说明缺：{k}')
    pre=(w13/'W14预习.md').read_text(encoding='utf-8')
    for k in ['multimodal.py','DASHSCOPE_API_KEY','自绘教学图片','自编教学音频','均未设置']:
        check(k in pre,f'W13 W14预习记录缺：{k}')
    check((ROOT/'.env.example').read_text(encoding='utf-8').count('your_')>=3,'缺 W14 密钥占位键')
    oss=w13/'开源改造'
    for f in ['README.md','许可证核查表.md','改造说明.md','运行记录.md','idiom_pinyin.py']:
        check((oss/f).is_file(),'W13 开源改造缺交付物：'+f)
    lic=(oss/'许可证核查表.md').read_text(encoding='utf-8')
    for k in ['代码许可','数据或模型许可','MIT','CC BY-SA','pinyin-data']:
        check(k in lic,f'W13 许可证核查表缺：{k}')
    fork=(oss/'idiom_pinyin.py').read_text(encoding='utf-8')
    for k in ['[改造 A]','[改造 B]','[改造 C]','[改造 D]','teaching=False']:
        check(k in fork,f'W13 改造版缺源码改动标记：{k}')
    outs=(oss/'evidence'/'改造版运行输出.txt').read_text(encoding='utf-8')
    check('登记条数： 8' in outs and '[非汉字:' in outs,'W13 改造版运行输出未体现改动生效')
    check('86 insertions(+)' in (oss/'evidence'/'改动对照.diff').read_text(encoding='utf-8'),
          'W13 改动对照 diff 摘要异常')
    w14 = ROOT/'week14_多模态'/'evidence'
    qwen = json.loads((w14/'qwen_result.json').read_text())
    check(qwen['audio']=='student_speech.wav' and qwen['raw']==(w14.parent/'data/audio_script.txt').read_text().strip(), '千问样例与原稿不一致')
    check(qwen['asr']=='qwen3.8-omni-flash' and qwen['model']=='qwen-plus' and bool(qwen['feedback'].strip()), '千问模型或点评缺失')
    trials = json.loads((w14/'30.json').read_text())
    check(len(trials)==30 and all(t['stopped'] and float(t['log'][0].split()[-2]) < 300 for t in trials),
          'W14 连续打断测试未通过')
    for name in ('ASR','TTS','VAD','clip'):
        check((w14/(name+'.png')).read_bytes().startswith(b'\x89PNG'), 'W14 截图格式错误 '+name)
    raw = json.loads((w14/'asr.json').read_text())
    reply = json.loads((w14/'cloud.json').read_text())
    check(raw['raw']==reply['raw'] and len(raw['cards'])==2 and bool(reply['feedback']), 'W14 转写和点评核对失败')
    bonus = ROOT/'week15_部署/evidence/bonus'
    clips = json.loads((bonus/'回听.json').read_text(encoding='utf-8'))
    hits = [w for w in raw['words'] if w['word'] in ('在','教师')]
    check(len(hits) == len(clips['results']) == 2 and clips['cards'].splitlines()==raw['cards'],
          '回听证据缺失或与原始识别不符')
    for word,play in zip(hits,clips['results']):
        check(word['word'] in play['button'] and abs(play['start']-word['start']+.45)<.25
              and abs(play['stop']-word['end']-.45)<.38, '回听偏离目标词 '+word['word'])
    check((bonus/'定位回听.mp4').read_bytes()[4:8]==b'ftyp','组合演示文件格式错误')
    check((bonus/'双端复测.png').read_bytes().startswith(b'\x89PNG'),'双端截图格式错误')
    record = json.loads((ROOT/'week09_工具调用/evidence/retrieve_trace.json').read_text(encoding='utf-8'))
    check(any(t.get('tool')=='retrieve' and '[S1]' in t.get('result','') for t in record['trace'])
          and all(v in record['answer'] for v in ('3245','1000')), 'W9 检索轨迹不完整')
    for relative in ('week05_本地部署/results/本机连接复验.json','week08/本地问答.json'):
        result=json.loads((ROOT/relative).read_text(encoding='utf-8'))
        check(bool(result['answer'].strip()),relative+' 缺本地回答')
    if errors:
        print('\n'.join('FAIL '+e for e in errors))
        print(f'{len(errors)} failures / {checks} checks')
        return 1
    print(f'PASS {checks} checks：必交文件、相对链接、同步副本、提示词结构、原始日志与同题实验均通过。')
    print('人工验收仍需：'+'；'.join(manifest['manual_checks']))
    return 0

if __name__=='__main__':sys.exit(main())
