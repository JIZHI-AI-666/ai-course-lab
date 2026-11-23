# W11 多步规划预习（W10 作业 4）

已完成本地真实运行，模型为 qwen2.5:1.5b，嵌入模型为 nomic-embed-text:w7-f16。
[完整输出](evidence/04_planner运行.txt)包含四个执行步骤及结果。PNG 为真实日志排版图片，不冒充终端原生截图。

此前预习运行在独立课程副本中完成；准确代码保留于 [prestudy_snapshot](prestudy_snapshot)，未包含 .env、密钥或数据库。

重跑此前环境（仓库根目录）：
```sh
python -m pip install openai requests python-dotenv langchain-community langchain-text-splitters langchain-ollama langchain-chroma
LOCAL_MODEL=qwen2.5:1.5b EMBED_MODEL=nomic-embed-text:w7-f16 NO_PROXY=localhost,127.0.0.1 python week11_智能体/prestudy_snapshot/week11_智能体/planner_agent.py
```
需要 Ollama 已启动且安装上述模型；无云端密钥时使用本地模式。

对教师骨架的修正：过滤计划开场白、校验四步任务、执行提示补上课文题目。没有用预制答案冒充模型输出。
原始计划中的“智者相助”不准确：智叟质疑愚公；生成教案仍需对照课文审核。
“待人工确认”是原程序的打印标签，没有实际阻塞审批。

若教师要求原生终端截图，重跑上述命令后截图；现有图片仅为可阅读的日志副本。
