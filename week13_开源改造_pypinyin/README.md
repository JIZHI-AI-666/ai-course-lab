# 开源自选：pypinyin 汉语课堂注音改造（A 档）

面向国际中文教师：将词语转为带调拼音，支持教师多音词覆盖表，导出课堂题库可读的 JSON。用于 Capstone 的“成语→注音提示”，不会把注音结果当成成语有效性判定。

## 启动
在本目录运行（Python 3，无需 pip 安装；已附原库源码）：

```bash
python3 -m pypinyin 重庆银行
python3 -m pypinyin --lesson-dict lesson_phrases.json --lesson-json -s TONE3 重庆银行 长大
python3 -m pypinyin --lesson-json --neutral-five -s TONE3 衣裳
python3 -m unittest -v test_lesson.py
```

上游原版：pypinyin 0.55.0。wheel 的 SHA256 见 upstream/provenance.json。已真实运行原版，记录在 evidence/原项目运行.txt；不是只写“可以运行”。

## 三处源码逻辑改造

均位于 `pypinyin/runner.py`，不是单独套一个外壳。
1. `get_parser` / `load_lesson_dictionary` / `main`：新增 --lesson-dict，完整校验教师词典后再加载，校验字数、读音列表和字符，防止坏 JSON 或错位注音进入课堂词库。
2. `get_parser` / `main` 参数传递：新增 --neutral-five，将轻声选项传给原转换器，让 TONE3 的“衣裳”显式显示 yi1 shang5。此参数只标记词典已有轻声，不自动推断所有口语变调。
3. `main` 输出分支：新增 --lesson-json，保留原文、风格、多音候选与“需教师复核”标记；不误称标点、英文片段一定与单个汉字一一对应。与 slug 不兼容时明确报错。
4. 转换异常时用 finally 恢复标准输出，避免吞掉后续报错。

`upstream/runner.py` 是未经修改的原文件，`upstream_to_lesson.diff` 是实际差异。其余 pypinyin 源码保留原样。三个风格、词典覆盖、错误词典、多音字、轻声、原版兼容等 9 项测试通过。

## 交付物
- 可运行：上述命令；运行结果及截图在 evidence。
- 改造说明：本页“三处源码逻辑改造”。
- 许可证：许可证核查表.md 与三份许可文件。
- 改动对照：upstream_to_lesson.diff。
- AI 披露：AI使用披露.md。

限制：教学词典中的读音由教师最终复核；不接 ASR、不联网、不用模型权重。本人阅读源码和亲自修改的验收仍需完成，不能把 AI 补全等同于本人独立改造。
