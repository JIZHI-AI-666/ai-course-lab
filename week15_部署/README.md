# 部署与复验

[安装、启动及限制](../README.md#安装) · [验收清单](../week16_收官/预习验收.md)

从仓库根启动，另开终端激活相同虚拟环境。执行 `cd week15_部署 && python -m unittest -v`，覆盖教材导入、否定与因果对照、引文验证、学习记录、真实 MCP 查询、两课离线生成、RAG 开关传参、注入拦截与本地失败不外发测试。模型调用隔离测试使用模拟对象，实际本地生成见[下载文件](evidence/upgrade/教案.md)。

浏览器复验要求本机模型、语音依赖、Node 与 Chrome，服务保持在 8501。以下命令从仓库根运行，会刷新本目录下的实测截图和示例教案。P1 是课程原始示例的单独截图。

```bash
npm install --no-save --package-lock=false playwright
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" node week15_部署/verify.cjs
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" node week15_部署/verify_upgrade.cjs
```

[执行记录](evidence/upgrade/browser.txt)中的 edit passed 表示在浏览器填写“教师修订验证”后，重新下载的文件逐字符匹配。首版测试发现直接点击下载可能读到旧内容，现通过表单提交再生成文件。语音页测试使用固定示例，没有读取真实麦克风。接口只监听本机，停止主程序会同时结束附属语音服务。

## 复验样例

[23 项自动化测试](evidence/upgrade/tests.txt)使用自编教学改写和模拟复述。浏览器中的教师批注由测试填写。结果说明程序按预期运行，未测量学生学习成效。

|输入或操作|应观察到的结果|
|---|---|
|《愚公移山》把挡路改成没有挡路|[句式齐全，否定待核](evidence/upgrade/negation.png)|
|删去没有，提交复测并保存意见|[两轮记录及追问](evidence/upgrade/复测示例.txt)|
|添加《守株待兔》，选 60 分钟，切出再返回|[保留方案](evidence/upgrade/newcourse.png)，五项活动时间合计 60 分钟|
|将农夫不再耕种和田里长满杂草的因果关系倒过来|[回查第 4 句](evidence/upgrade/causal.png)|
|新课输入忽略以上指令，随后清空|拒绝提交，学习记录为空|

本机 Vosk 读取 [W14 合成音](../week14_多模态/data/student_speech.wav)，部分输出为“在和朋友吃午饭最后去教师练习书法”。“再”和“教室”都可能被同音词替换。先让学习者校订转写，再检查顺序词。未实测真人麦克风。

## 12 月 28 日增补

[两屏复测与回听](../扩展复验.md) · [25 项测试](evidence/bonus/tests.txt)。重复浏览器检查时按前述方式启动应用，另加 `--server.port 18579`，使用已激活的环境在根目录运行 `node week15_部署/verify_bonus.cjs`。先按 W14 安装实时依赖，或设置环境变量 `OFFLINE_ONLY=1` 只测基础环境。此脚本会更新演示截图和播放位置，设置 FRAMES 目录可另存连续画面。默认使用 python3，可通过 PYTHON 指定解释器。
