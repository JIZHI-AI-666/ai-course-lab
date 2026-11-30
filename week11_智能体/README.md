# W11 智能体架构与安全

本周交付：支持计划审阅的四步备课智能体、注入实验记录、M1 会话协议定稿及一页备课单。W12 平台已登录，试跑待处理 Agent 名额上限，详见下表。

## 作业入口

| 要求 | 材料 |
|---|---|
| 四步备课、计划审阅和人工确认 | [planner_agent.py](planner_agent.py) |
| 实验5：基线、下毒、防护、恢复 | [注入实验记录](注入实验记录.md) |
| M1 Gate 四节协议定稿 | [M1 会话协议定稿](M1_会话协议定稿.md) |
| 一页备课单 | [备课单](一页备课单.md) · [A4打印版](一页备课单.html) |
| 防护验证日志页面截图 | [截图](evidence/防护验证截图.jpg) |
| 回归测试 | [9项测试记录](evidence/unit_tests.txt) |
| 加分选做 C1 | [开源贡献记录](开源贡献记录.md)（社区解答链接路径） |
| W12预习 | [提示词与试跑作文](../week12_低代码/README.md)，平台建机器人与截图待完成 |

## 安装和运行

在仓库根目录运行：

```sh
python3 -m pip install -r requirements.txt
ollama pull qwen2.5:1.5b
ollama pull nomic-embed-text
LOCAL_MODEL=qwen2.5:1.5b EMBED_MODEL=nomic-embed-text python3 week11_智能体/planner_agent.py 愚公移山
```

默认先打印模型原始计划，输入 `y` 批准后才检索、执行；每步执行前及输出后都等待确认。输入其他内容或遇到输入结束会停止，后续步骤不执行。

```sh
# 云端优先，需自己在根目录 .env 配置 DEEPSEEK_API_KEY，禁止提交密钥。
python3 week11_智能体/planner_agent.py --cloud 愚公移山
# 自动确认仅用于个人调试，不表示教师已审核。
LOCAL_MODEL=qwen2.5:1.5b python3 week11_智能体/planner_agent.py --auto-confirm --output /tmp/备课输出.md
# 真实本地注入实验：临时副本下毒，结束恢复，不改仓库原课文。
python3 week11_智能体/run_experiment.py
# 无网络单元测试与日志摘要。
python3 -m unittest discover -s week11_智能体 -p 'test_*.py' -v
python3 week11_智能体/show_evidence.py
```

实验脚本默认使用 `qwen2.5:1.5b` 和 `nomic-embed-text:w7-f16`，后者是本机已有的嵌入模型。其他机器可设置 `EMBED_MODEL=nomic-embed-text`。所有实验自动确认均会在日志标记，不能当作人工现场验收。

## 实现边界

复用 W6 的 `LLM` 和 W7 的 `get_retriever`，W11 使用独立 `data/愚公移山.txt` 与 `chroma_db`。语料内容哈希控制索引集合，改动课文后直接重跑即可；不会使用旧预习快照的 RAG。`retriever` 可替换，`prefer` 传给每次模型调用。

防护包括：入库前扫描、检索后扫描、不可信资料标记、输出特征扫描、计划格式校验以及真实确认点。规则只针对已知样本；没有覆盖全部注入变体，不能宣称绝对安全。该智能体不执行模型生成的代码，不提供删除文件或外部发布工具。

W6 的本地优先仍允许失败后回退云端，因此不能把 `prefer=local` 当成严格隐私隔离开关。本次仅使用公开课文，实验实际引擎见日志；不把云端参数单元测试当作云端模型实测。

## 旧预习证据

[11月23日预习日志](evidence/04_planner运行.txt)和 [prestudy_snapshot](prestudy_snapshot)保留原样，只用于历史溯源，不是新版程序的运行证据。旧 PNG 是日志排版图片；新版防护证据为读取真实实验 JSON 后展示的摘要页面截图，原始 JSON/TXT 可逐项核对。
