# 部署与复验

[安装、启动及限制](../README.md#安装) · [验收清单](../week16_收官/预习验收.md)

从仓库根启动，另开终端激活相同虚拟环境。执行 `cd week15_部署 && python -m unittest -v`，包括真实 MCP 查询、两课离线生成、RAG 开关传参、注入拦截与本地失败不外发测试。模型调用隔离测试使用模拟对象，实际本地生成见[下载文件](evidence/教案.md)。

浏览器复验要求本机模型、语音依赖、Node 与 Chrome，服务保持在 8501。以下命令从仓库根运行，会刷新本目录下的实测截图和示例教案。P1 是课程原始示例的单独截图。

```bash
npm install --no-save --package-lock=false playwright
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" node week15_部署/verify.cjs
```

[执行记录](evidence/browser.txt)中的 edit passed 表示在浏览器填写“教师修订验证”后，重新下载的文件逐字符匹配。首版测试发现直接点击下载可能读到旧内容，现通过表单提交再生成文件。语音页测试使用固定示例，没有读取真实麦克风。接口只监听本机，停止主程序会同时结束附属语音服务。
