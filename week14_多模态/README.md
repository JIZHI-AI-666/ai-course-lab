# Capstone v2.0 · 看图说周末

此页记录 W14 独立语音模块。完整作品请从[华文智伴教师工作台](../README.md#安装)启动，另见[双词定位复测](../扩展复验.md)。

面向 HSK 3–4 的口语练习。教师打开一张自编计划表，让学生按“先、再、最后”讲述，听完后对照转写、回听易混词，再打断点评重说一遍。上线方式选用 **macOS 本机 Web 服务**，课堂投屏，不开放局域网或公网。

|作业|交付入口|
|---|---|
|1 · 多模态|[接入记录、评分要点、反馈与授权](multimodal_feature.md) · [图像题](evidence/cloud.json) · [千问单密钥转写与点评](evidence/qwen_result.json)|
|2 · 语音|[M3 服务边界与测试](M3.md) · [ASR](evidence/ASR.png) · [朗读](evidence/TTS.png) · [打断](evidence/VAD.png)|
|3 · Capstone|本页安装、启动、已知限制与作品盘点|
|4 · 开源改造及组合创新|[五件交付物与复演](开源改造.md) · [许可核查](许可证核查表.md)|
|5 · 贡献归档|[开源贡献记录](开源贡献记录.md)|

旧版助手能处理文字，无法从转写疑点跳回原音。本版用 Vosk 取得词边界，传给 W13 改造的 pypinyin 比较读音，在示例上直接定位“在／再”和“教师／教室”。第一组需要辨义，第二组值得回听声调。

![口语练习截图](evidence/ASR.png)

## 安装

使用 macOS、Python 3.12、Chrome 和系统中文声音 Tingting。从仓库根执行，保留 W6 和 W13 目录。模型约 42 MB，不随仓库分发。

```bash
cd week14_多模态
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
curl -fL https://alphacephei.com/vosk/models/vosk-model-small-cn-0.22.zip -o cn.zip
echo "3af8b0e7e0f835ae9d414ce5df580237a3cfb08d586c9fbbb0f7ff29ad5b14ba  cn.zip" | shasum -a 256 -c - && unzip -q cn.zip
say -v Tingting '请介绍你的周末计划'
```

如已有模型，设置 VOSK_MODEL 指向解压目录即可。实时生成点评可选用本机运行的 Ollama，先执行 `ollama pull qwen2.5:1.5b`，缺模型时提供固定提示。示例免密钥运行。

## 启动

```bash
python3 app.py
```

打开 [本机课堂](http://127.0.0.1:8714)。点击「识别示例」运行识别并播放点评，点词卡回听。戴耳机开启麦克风，点击「朗读点评」，在播放中说一句新计划，观察状态回到「正在听」，静音半秒后看新转写。结束时关闭麦克风，终端按 Ctrl+C 退出。

- 复验可执行 `bash check.sh` 和 `python3 lesson.py`。浏览器验收需另装 Node 与 Playwright，在服务运行时执行 `npm install --no-save --package-lock=false playwright && CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" node verify.cjs`，会刷新截图和 30 轮记录。
- 千问单密钥复验可运行 `python3 qwen_w14.py --workspace --dialog`，先输入北京业务空间的 OpenAI 兼容 Base URL，再在弹窗输入完整百炼密钥。也可从环境变量 DASHSCOPE_API_KEY 读取密钥，省略 --dialog。脚本会向百炼提交自编 WAV 和转写，最多三次调用，可能计费。复验结果写入本目录 qwen_result.json，保留 evidence 下的首次成功记录。
- 重新生成云端材料时，在环境中配置 DEEPSEEK_API_KEY，执行 `python3 cloud.py`。该脚本只有额外提供 OPENAI_API_KEY 并运行 `python3 cloud.py --voice` 才会把固定合成音交给云端 ASR 和 TTS，生成独立记录。两条命令会调用付费服务。禁止提交密钥和 .env。

## 已知限制

页面展示预生成的云端图像题和示例点评，每次点击示例重新识别音频。麦克风使用本地模型，语音过轻或环境噪声可能误触发。单轮约 29 秒封顶。词卡规则只覆盖两个示例语境，实时语音不持久化、不提供片段回放。暂停不等于取消，请用「停止」。浏览器若限制自动播放，可手动点击音频控件。未实现多端同步、服务端硬取消或真实学生口语评分。

## W8–W13 盘点

以下入口相对仓库根目录。历史项目使用各自 README 所列依赖。[本次复查](evidence/check.txt)实跑 W9、W11、W12、W13 的工具、测试和教学函数，未将单项测试记作全量模型复跑。

|周|作品与启动|可核验证据及本版取舍|
|---|---|---|
|W8|[中文助手](../week08_助手v1.0/README.md) · python3 week08_助手v1.0/assistant_v1.py --no-rag|[历史演示](../week08_助手v1.0/answer_log.md)，沿用中文学习场景|
|W9|[工具调用](../week09_工具调用/README.md) · python3 week09_工具调用/tool_agent.py|计算工具 35×24 返回 840，独立保留|
|W10|[生词 MCP](../week10_MCP/README.md) · python3 week10_MCP/demo_client.py|[历史客户端证据](../week10_MCP/evidence/mcp_run.png)，本次单机不启动 MCP|
|W11|[备课智能体](../week11_智能体/README.md) · python3 week11_智能体/planner_agent.py 愚公移山|9 项测试通过，借用轮次取消约定|
|W12|[作文导师](../week12_低代码/README.md) · python3 week12_低代码/subject_tutor.py|三类情绪分支实跑，写作反馈仍可独立使用|
|W13|[成语游戏](../week13_小游戏/subject_game.html) · 浏览器打开 HTML，另运行 python3 week13_小游戏/开源改造/idiom_pinyin.py|登记 8 条，复用逐字注音接口|

## 五分钟演示

第一分钟出示图片并请学生造句。第二分钟比较转写和原稿。第三分钟回听两个疑点，说明为何不能自动扣分。第四分钟插话打断，再展示新一轮点评。最后一分钟对照时间日志说明本地处理、授权和失败回退。AI 分工见[使用披露](开源改造.md)。
