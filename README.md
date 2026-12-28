# 华文智伴 · 国际中文智能备课与复述练习

**刘静 · f25210111 · 407P1122**　[期末作品入口](f25210111_刘静_CapstoneV2.0/README.md) · [项目报告](项目报告.md) · [预习与六件盘点](week16_收官/预习验收.md) · [贡献记录](week16_收官/开源贡献记录.md)

[百度网盘观看教学实录](https://pan.baidu.com/s/1H6VFZ0WagDrKM6AKBkutHQ?pwd=9anu)（提取码 `9anu`） · [GitHub 备用下载 · 1 分 52 秒](https://raw.githubusercontent.com/JIZHI-AI-666/ai-course-lab/main/f25210111_刘静_CapstoneV2.0/demo.mp4) · [现场路演 PPT](f25210111_刘静_CapstoneV2.0/华文智伴_现场路演.pptx) · [下载完整源码](https://github.com/JIZHI-AI-666/ai-course-lab/archive/refs/heads/main.zip) · [Release v2.0](https://github.com/JIZHI-AI-666/ai-course-lab/releases/tag/v2.0)

视频采用合成旁白和模拟复述，记录本机离线模式的实际操作。00:12 导入《守株待兔》，00:44 进入复述，00:55 发现因果倒置，01:15 教师批注，01:35 查看两稿。若浏览器没有直接播放，请下载 MP4 打开。

教师导入一篇课文，选择重点词和句式，导出教案与学生练习单。学生复述后，教师对照原句批注，再比较两次回答。应用在本机运行，支持无密钥的离线教学。

[60 分钟教案](week15_部署/evidence/upgrade/新课示例.md) · [学生练习单](week15_部署/evidence/upgrade/学生练习单.txt) · [两次复述对照](week15_部署/evidence/upgrade/复测示例.txt) · [测试与复验](week15_部署/README.md)

![因果顺序核对](week15_部署/evidence/upgrade/causal.png)

## 安装

**换电脑用**　[下载 main 完整压缩包](https://github.com/JIZHI-AI-666/ai-course-lab/archive/refs/heads/main.zip)，完整解压到可写目录，安装 Python 3.12。Mac 双击 [启动华文智伴.command](启动华文智伴.command)，Windows 安装 Python Launcher 后双击 [启动华文智伴.bat](启动华文智伴.bat)。也可在根目录用 Mac 的 `python3.12 启动华文智伴.py` 或 Windows 的 `py -3.12 启动华文智伴.py`。首次联网安装，后续可离线示范。不要复制其他电脑的 .venv。保持终端打开，按 Ctrl+C 结束。Windows 启动脚本尚未实机验证。

**无需账号试用**　默认「离线示范」。选「复述诊断」检查默认句，删去“没有”再提交。侧栏可开启只读投屏。教师端仅限本机，第二台设备只看匿名标签。[投屏步骤、逐词回听与历周扩展](扩展复验.md) · [回听演示短片](week15_部署/evidence/bonus/定位回听.mp4)。v2.0 标签保留发布时快照，以上增补在 main。

**手动安装**

从仓库根目录运行。测试环境为 macOS、Python 3.12。基础版无需 API Key。

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r week15_部署/requirements.txt
```

Windows 可使用 `py -3.12 -m venv .venv` 和 PowerShell 的 `.venv\Scripts\Activate.ps1`。保留各周目录，入口会跨周导入词表、教材和工具。

## 启动

```bash
python -m streamlit run week15_部署/app.py --server.address 127.0.0.1
```

打开 [本机课堂](http://127.0.0.1:8501)。端口被占用时在命令后加 `--server.port 8502` 并打开相应端口。

1. **自带教材**　在「教材管理」使用《守株待兔》示例或换成自己的课名和正文。可粘贴或上传 UTF-8 TXT、DOCX，文件不超过 2 MB，正文至少 15 个汉字、两句，最多 5000 字符。先确认授权并脱敏。
2. **备课**　点「添加并开始备课」，选择「离线示范」、HSK 4、因果解释、60 分钟，调整重点词后点「生成备课方案」。核对原文、预教词和参考答案。教师修改后点「应用修订」，再下载教案。学生练习单按原始题目单独生成，教案中的手工改题需同步核对。
3. **复述与复测**　在《守株待兔》的「复述诊断」输入“因为田里长满了杂草，所以农夫不再耕种。”检查后应定位到第 4 句。调换两分句并提交复测，填写教师意见，在「学习记录」下载对照。另可选择《愚公移山》检查默认例句中的“没有挡路”，删去“没有”后再试。
4. **本地模型**　安装并启动 Ollama，执行 `ollama pull qwen2.5:1.5b`。选择「本地优先」并启用知识库，核查导入草稿与检索段落。取消自动执行可逐步确认。复述找到相关原句后可请求本地追问。服务不可用时可切回离线示范。
5. **词汇与注音**　查询词级会启动 W10 MCP 子进程。切到《周末计划》可练习“先、再、最后”。
6. **拓展活动**　成语接龙可输入“山高水长”。看图页内置合成音和千问实测转写。实时识别与打断另需 macOS Tingting、`python -m pip install vosk==0.3.44` 和[中文模型安装步骤](week14_多模态/README.md#安装)，将模型解压在 week14_多模态 下。点击「启动本机语音页」后进入练习，无需另起旧服务。
7. **可选云端**　仅在配置环境变量 DEEPSEEK_API_KEY 后选「云端优先」。发送内置教学信息给 deepseek-flash，可能计费。两种模型模式独立，失败时手动切换，避免误上传。退出服务按 Ctrl+C。

## 已知限制

- 适合教师本机小范围试用。课时可选 30、45、60、90 分钟，等级为 HSK 3–5。词表命中比例仅表示已收录词中的达标占比。新课按分词、原句与关键词设计题目，教师需核查分词和题目适切性。
- 复述检查覆盖目标句式、局部否定和显式“因为……所以……”两分句原样互换。近义改写、主客体颠倒、复杂否定可能漏报或误报。引文匹配不能证明模型推理正确。无自动分数。
- 录音需浏览器授权，复述页限 60 秒，识别结果可改。游戏与看图语音仍是固定场景。自带教材不可选云端。云端教案分支本轮未实测。
- 当前会话按教材、目标和等级区分记录，不区分学生。换人前下载所需材料并清空课堂数据。刷新可能丢失内容，重新生成会替换旧教案。无多人账号、长期存储或真实班级效果数据。

## 学期作品集


《人工智能在学习环境中的应用与实践》；学科方向：国际中文教育。仓库：[JIZHI-AI-666/ai-course-lab](https://github.com/JIZHI-AI-666/ai-course-lab)。

## 每周交付索引

| 周次 | 主题 | 可直接读取的交付物 |
|---|---|---|
| W1 | 环境与 AI 学科任务 | [hello.py](week01_环境/hello.py)、[AI任务单](week01_环境/ai任务单.md)、[环境运行记录](week01_环境/环境验证记录.md) |
| W2 | 提示词工程 | [7个模板](week02_提示词/prompt-library/README.md)、[提示词迭代实录](week02_提示词/prompt-library/prompt_iteration_log.md) |
| W3 | Python 与 AI 结对编程 | [vocab_tool.py](week03_Python/vocab_tool.py)、[AI辅助编程实录](week03_Python/AI辅助编程实录.md)、[练习.txt](week03_Python/练习.txt)、[语法复习卡片](week03_Python/语法复习卡片.md) |
| W4 | 第一次 API 调用 | [week4_api_bot.py](week04_API/week4_api_bot.py)、[chat_log.txt](week04_API/chat_log.txt)、[参数体验记录](week04_API/参数体验记录.md)、[密钥安全自查表](week04_API/密钥安全自查表.md) |
| W5 | 本地部署 | [ollama_notes.md](week05_本地部署/ollama_notes.md)、[统一题目](week05_本地部署/questions.json)、[原始回答与指标](week05_本地部署/results) |
| W6 | 双引擎封装 | [代码与运行入口](week06_双引擎/README.md)、[五组边界测试](week06_双引擎/week06_test_log.md)、[RAG学科文本](week06_双引擎/学科文本_预习RAG.md) |
| W7 | RAG 学科问答 | [运行与交付入口](week07_RAG/README.md)、[六组幻觉对照](week07_RAG/hallucination_log.md)、[第八周规划](week07_RAG/week08_plan.md) |
| W8 | 阶段项目一 · 助手 v1.0 | [助手说明与四段式 README](week08_助手v1.0/README.md)、[assistant_v1.py](week08_助手v1.0/assistant_v1.py)、[演示记录](week08_助手v1.0/answer_log.md)、[5行流水线映射表](week08/rag_mapping.md)、[读数笔记](week08/read_notes.md)、[反思](week08/reflect.md)、[互评记录](week08/peer_review.md) |
| W9 | 智能体原理 · 工具调用 | [周入口 README](week09_工具调用/README.md)、[tool_agent.py](week09_工具调用/tool_agent.py)（5 个工具，含课程检索）、[3条调用轨迹记录](week09_工具调用/call_log.md)、[原始轨迹JSON](week09_工具调用/evidence/trace_run_20261116.json)、[作业1 失败案例会诊](week09_工具调用/作业1_失败案例会诊.md)、[作业2 第4个工具](week09_工具调用/作业2_第4个工具_课文难度评估.md)、[作业3 W10预习](week09_工具调用/作业3_W10预习_三句辨析.md)、[作业4 smolagents加分项](week09_工具调用/作业4_smolagents加分项.md) |
| W10 | MCP 与会话协议 | [周入口](week10_MCP/README.md) |
| W11 | 智能体架构与安全 | [本周入口](week11_智能体/README.md)、[注入实验记录](week11_智能体/注入实验记录.md)、[M1 定稿](week11_智能体/M1_会话协议定稿.md)、[一页备课单](week11_智能体/一页备课单.md) |
| W12 | 低代码编排与阶段项目二 | [周入口](week12_低代码/README.md)、[代码版智能体](week12_低代码/subject_tutor.py)、[选型反思](week12_低代码/选型反思.md)、[情绪标签映射](week12_低代码/情绪标签映射.md) |
| W13 | 学科小游戏与形象落地 | [周入口](week13_小游戏/README.md)、[可玩定稿](week13_小游戏/subject_game.html)、[走读笔记](week13_小游戏/走读笔记_54行源码.md)、[手工修改说明](week13_小游戏/手工修改说明.md)、[三轮迭代](week13_小游戏/迭代记录_三轮.md)、[M2 边界](week13_小游戏/M2_形象驱动服务边界.md)、[W14预习](week13_小游戏/W14预习.md)、[开源改造](week13_小游戏/开源改造/README.md) |
| W14 | 看图说周末 · 口语模块 | [运行入口](week14_多模态/README.md) · [实验记录](week14_多模态/multimodal_feature.md) · [语音验收](week14_多模态/M3.md) · [开源改造](week14_多模态/开源改造.md) · [贡献记录](week14_多模态/开源贡献记录.md) |
| W15–16 | 收官 | [部署源码](week15_部署/app.py) · [课堂验收](week16_收官/预习验收.md) · [期末报告](项目报告.md) |

[逐项验收索引](作业验收索引.md) · [文件清单](submission_manifest.json) · [自查结果](验收结果.md)

## 目录约定

```text
ai-course-lab/
├── week01_环境/        hello.py、AI任务单、环境记录
├── week02_提示词/      prompt-library/、archive/
├── week03_Python/      vocab_tool.py、data/、练习与实录、evidence/、archive/
├── week04_API/         API代码、chat_log.txt、实验记录、evidence/、archive/
├── week05_本地部署/    部署笔记、questions.json、results/
├── week06_双引擎/      llm.py、边界测试、学科文本、evidence/
├── week07_RAG/         RAG代码、data/、六组对照、evidence/、W8规划
├── week08_助手v1.0/    阶段项目一：assistant_v1.py、四段式README、演示记录、映射表
├── week09_工具调用/    手写工具调用循环：tool_agent.py（4工具）、轨迹与会诊、课后作业1-4、evidence/
├── week13_小游戏/      实验4定稿 subject_game.html、assets/、versions/、evidence/、开源改造/、W14预习素材/
├── tools/             仓库完整性检查
├── weekpath.py         跨周导入与配置加载
└── README.md / 作业验收索引.md / submission_manifest.json / 验收结果.md
```

每周 README 是该周入口；作业正文直接可读，不需要解压。`evidence/` 保存原始实验依据，`results/` 保存模型结果，`archive/` 仅保存旧版与旧压缩包。同一交付物只保留一个当前入口。

## 运行

需要 Python 3.10+。W1/W3 仅用标准库；W4 安装 requirements.txt。

```bash
python week01_环境/hello.py
python week03_Python/vocab_tool.py
python week03_Python/vocab_tool.py --mode fill --output week03_Python/填空练习.txt
python -m pip install -r requirements.txt
# 复制 .env.example 为 .env，在本机填入自己的密钥
python week04_API/week4_api_bot.py --batch
python week04_API/week4_api_bot.py --experiment
python week08_助手v1.0/assistant_v1.py
# W9 工具调用：本机 Ollama 口径（无需密钥）
# export DEEPSEEK_BASE_URL=http://localhost:11434/v1 DEEPSEEK_MODEL=qwen2.5:1.5b
python week09_工具调用/tool_agent.py
python tools/check_submission.py
```

W5 复现见 [本地部署说明](week05_本地部署/README.md)。日志与结果中的时间是其实际记录时间；本次整理不修改旧实验时间或旧 Git 提交。`week04_API/chat_log.txt` 是审核后的课程公开日志，新运行写入被忽略的 week04_API/local_logs/，不得直接提交真实学生材料或 .env。

## 验收边界

完整性程序检查文件、链接、同步副本和实验结构，不代替教师打分。本人逐行讲解、现场运行、雨课堂链接登记与截止时间由教师验收。第一、二周原始讲义未提供，相关材料按现有课程上下文整理；第三至八周按所提供讲义对应。

## 第十周 MCP 与工具生态

[课堂实操与四项作业](week10_MCP/README.md)：三工具真实调用、实验记录、M1 协议草案及 planner 预习日志。

## 第十一周 智能体架构与安全

[多步规划与注入实验](week11_智能体/README.md)：planner_agent.py 计划审阅与四步备课、注入实验四组证据、防护措施与验证、M1 会话协议定稿、一页备课单。

## 第十二周 低代码编排与阶段项目二

[阶段项目二 · 学科教学智能体](week12_低代码/README.md)：题目「作文批改」，同题双路——代码版 `subject_tutor.py`（本机 Ollama）与 Coze 平台版各跑一遍。

- 可演示：三段式反馈 + 每段课文例句 + 「需教师复核」标注，情绪标签三类各触发一次
- [选型反思](week12_低代码/选型反思.md)：三维度打分 + 场景论证 + 平台停服/归档与迁移回应
- [情绪标签映射](week12_低代码/情绪标签映射.md)：判定规则与「标签 → 表情」映射（W13 消费）
- [W13 试玩记录](week12_低代码/W13试玩记录.md)：成语接龙试玩实录与源码判定逻辑
- [开源贡献记录](week12_低代码/开源贡献记录.md)：C2 本机复现与上游 Issue #3634

## 第十三周 学科小游戏与形象落地

[实验 4 定稿](week13_小游戏/README.md)：单文件 `subject_game.html` 双击可玩，四条判定 + 情绪标签驱动的三类表情 + L0 降级 + 连击音效，纯前端不联网。

- [走读笔记](week13_小游戏/走读笔记_54行源码.md)：54 行基线的结构 / 样式 / 逻辑三段定位（实验 4 红线自证）
- [手工修改说明](week13_小游戏/手工修改说明.md)：8 处改动覆盖结构 / 样式 / JS 判定段
- [三轮迭代](week13_小游戏/迭代记录_三轮.md)：能玩 → 反馈感 → 氛围，含两处自身缺陷修复记录
- [M2 形象驱动服务边界](week13_小游戏/M2_形象驱动服务边界.md)：输入（情绪标签）→ 输出（形象帧/气泡参数）+ 降级路径
- [W14 预习](week13_小游戏/W14预习.md)：79 行 multimodal.py 走读、选「看」为主线、自绘图片与自编音频、密钥状态如实记录
- [开源项目改造](week13_小游戏/开源改造/README.md)：pypinyin 0.55.0，9.4 五件交付物齐备，代码 MIT 与数据许可分清查证
