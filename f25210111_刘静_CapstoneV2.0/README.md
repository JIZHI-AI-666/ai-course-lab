# 华文智伴　国际中文教师工作台

刘静 · f25210111 · 407P1122 · Capstone v2.0

从一段课文出发，找出要预教的词，生成并修订一份课时方案，再用复述检验学习者能否说清因果或顺序。

[安装与启动](../README.md#安装) · [源码](../week15_部署/app.py) · [项目报告](../项目报告.md) · [交付盘点](../week16_收官/预习验收.md) · [贡献记录](../week16_收官/开源贡献记录.md)

## 期末六件交付物

1. [v2.0 发布页](https://github.com/JIZHI-AI-666/ai-course-lab/releases/tag/v2.0) · [完整源码](https://github.com/JIZHI-AI-666/ai-course-lab/archive/refs/heads/main.zip) · [应用入口](../week15_部署/app.py)
2. [安装、启动与已知限制](../README.md#安装)
3. [百度网盘观看教学实录](https://pan.baidu.com/s/1H6VFZ0WagDrKM6AKBkutHQ?pwd=9anu)（提取码 `9anu`） · [GitHub 备用下载](https://raw.githubusercontent.com/JIZHI-AI-666/ai-course-lab/main/f25210111_刘静_CapstoneV2.0/demo.mp4)，1 分 52 秒，合成旁白，使用模拟学习数据。
4. [项目报告与 AI 使用披露](../项目报告.md)
5. [现场路演材料 · 五页 PPT](华文智伴_现场路演.pptx)
6. [开源贡献记录 C1–C4](../week16_收官/开源贡献记录.md)

## 课堂扩展

[下载 main 完整版](https://github.com/JIZHI-AI-666/ai-course-lab/archive/refs/heads/main.zip) 后从根目录启动。录屏与正式标签保留原版。main 新增匿名投屏和离线逐词回听。语音识别把“教室”写成“教师”时，单看转写容易误判学生。Vosk 定位原音，pypinyin 对比声调，教师可以回听后再决定是否纠正。[组合实录、贡献与教学边界](../扩展复验.md)

## 现场操作与复现

现场前 20 秒结合前两页对照因果关系。第 3 页切换到本机应用，用 90 秒完成下列操作。回到第 4、5 页，用 40 秒解释规则的适用范围与教师复核，最后留 30 秒提问。

- 在教材管理中添加默认示例《守株待兔》。选择 HSK 4、45 分钟、因果解释、离线示范。生成教案，下载[无答案练习单](守株待兔_学生练习单.txt)。
- 在复述诊断中提交“因为田里长满了杂草，所以农夫不再耕种。”核对第 4 句和因果顺序提示。
- 保存批注“请把农夫的行为写在前面，再说明田里发生的变化。”改成“因为农夫不再耕种，所以田里长满了杂草。”再提交。打开学习记录，核对[录屏实际下载的两次复述](守株待兔_复测记录.txt)。

录屏和现场材料使用同一篇教学改写。视频第二稿复用了原句，幻灯片末页另举换词改写，供教师判断。下表的 60 分钟方案是独立课时测试。

## 功能证据

|课堂任务|验收证据|
|---|---|
|导入新教材|[教材管理](../week15_部署/evidence/upgrade/materials.png) · [60 分钟教案](../week15_部署/evidence/upgrade/新课示例.md) · [无答案练习单](../week15_部署/evidence/upgrade/学生练习单.txt)|
|原意核查|[因果倒置](../week15_部署/evidence/upgrade/causal.png) · [否定变化](../week15_部署/evidence/upgrade/negation.png)|
|修改与复核|[第二次反馈](../week15_部署/evidence/upgrade/retry.png) · [首稿与最新稿](../week15_部署/evidence/upgrade/record.png) · [模拟学习记录](../week15_部署/evidence/upgrade/复测示例.txt)|
|教案生成与修订|[本地模型](../week15_部署/evidence/upgrade/plan.png) · [离线模式](../week15_部署/evidence/upgrade/weekend.png) · [导出文件](../week15_部署/evidence/upgrade/教案.md)|
|查找教材依据|[RAG 四段原文](../week15_部署/evidence/upgrade/rag.png) · [逐步确认](../week15_部署/evidence/upgrade/manual.png)|
|分级备词|[词表、拼音与 MCP 实查](../week15_部署/evidence/upgrade/words.png)|
|写作与安全|[句式与原意](../week15_部署/evidence/upgrade/writing.png) · [注入拦截](../week15_部署/evidence/upgrade/guard.png)|
|课堂拓展|[成语接龙](../week15_部署/evidence/upgrade/game.png) · [看图与口语](../week15_部署/evidence/upgrade/voice.png) · [语音打断测试](../week14_多模态/M3.md)|
|运行核验|[23 项测试](../week15_部署/evidence/upgrade/tests.txt) · [浏览器验证](../week15_部署/evidence/upgrade/browser.txt)|

本目录为提交索引。请获取完整仓库，单独下载本目录无法运行。
