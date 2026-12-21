# AI 课程作品集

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
| W9 | 智能体原理 · 工具调用 | [周入口 README](week09_工具调用/README.md)、[tool_agent.py](week09_工具调用/tool_agent.py)（4 工具）、[3条调用轨迹记录](week09_工具调用/call_log.md)、[原始轨迹JSON](week09_工具调用/evidence/trace_run_20261116.json)、[作业1 失败案例会诊](week09_工具调用/作业1_失败案例会诊.md)、[作业2 第4个工具](week09_工具调用/作业2_第4个工具_课文难度评估.md)、[作业3 W10预习](week09_工具调用/作业3_W10预习_三句辨析.md)、[作业4 smolagents加分项](week09_工具调用/作业4_smolagents加分项.md) |
| W10 | MCP 与会话协议 | [周入口](week10_MCP/README.md) |
| W11 | 智能体架构与安全 | [本周入口](week11_智能体/README.md)、[注入实验记录](week11_智能体/注入实验记录.md)、[M1 定稿](week11_智能体/M1_会话协议定稿.md)、[一页备课单](week11_智能体/一页备课单.md) |
| W12 | 低代码编排与阶段项目二 | [周入口](week12_低代码/README.md)、[代码版智能体](week12_低代码/subject_tutor.py)、[选型反思](week12_低代码/选型反思.md)、[情绪标签映射](week12_低代码/情绪标签映射.md) |
| W13 | 学科小游戏与形象落地 | [周入口](week13_小游戏/README.md)、[可玩定稿](week13_小游戏/subject_game.html)、[走读笔记](week13_小游戏/走读笔记_54行源码.md)、[手工修改说明](week13_小游戏/手工修改说明.md)、[三轮迭代](week13_小游戏/迭代记录_三轮.md)、[M2 边界](week13_小游戏/M2_形象驱动服务边界.md)、[W14预习](week13_小游戏/W14预习.md)、[开源改造](week13_小游戏/开源改造/README.md) |
| W14 | 看图说周末 · Capstone v2.0 | [运行入口](week14_多模态/README.md) · [实验记录](week14_多模态/multimodal_feature.md) · [语音验收](week14_多模态/M3.md) · [开源改造](week14_多模态/开源改造.md) · [贡献记录](week14_多模态/开源贡献记录.md) |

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

每周 README 是该周入口；作业正文直接可读，不需要解压。`evidence/` 保存原始实验依据，`results/` 保存模型结果，`archive/` 仅保存旧版与旧压缩包。根目录只保留总索引、验收工具及共享配置；同一交付物只保留一个当前入口。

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
- [开源贡献记录](week12_低代码/开源贡献记录.md)：C2 issue 成稿与本机复现脚本

## 第十三周 学科小游戏与形象落地

[实验 4 定稿](week13_小游戏/README.md)：单文件 `subject_game.html` 双击可玩，四条判定 + 情绪标签驱动的三类表情 + L0 降级 + 连击音效，纯前端不联网。

- [走读笔记](week13_小游戏/走读笔记_54行源码.md)：54 行基线的结构 / 样式 / 逻辑三段定位（实验 4 红线自证）
- [手工修改说明](week13_小游戏/手工修改说明.md)：8 处改动覆盖结构 / 样式 / JS 判定段
- [三轮迭代](week13_小游戏/迭代记录_三轮.md)：能玩 → 反馈感 → 氛围，含两处自身缺陷修复记录
- [M2 形象驱动服务边界](week13_小游戏/M2_形象驱动服务边界.md)：输入（情绪标签）→ 输出（形象帧/气泡参数）+ 降级路径
- [W14 预习](week13_小游戏/W14预习.md)：79 行 multimodal.py 走读、选「看」为主线、自绘图片与自编音频、密钥状态如实记录
- [开源项目改造](week13_小游戏/开源改造/README.md)：pypinyin 0.55.0，9.4 五件交付物齐备，代码 MIT 与数据许可分清查证
