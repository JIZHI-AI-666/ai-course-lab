# 作业 4 · 开源项目自选（pypinyin 改造）

后续补证　[本版运行结果截图](evidence/运行实录.png)与[对应标准输出](evidence/运行实录.txt)取自 12 月 28 日重新运行，截图由浏览器排版真实输出。W13 当时待查的两个字典仓库已在 [W14 许可核查表](../../week14_多模态/许可证核查表.md)补查，保留当周记录。

讲义第九节：按 9.2 分级清单自选项目改造，交 9.4 五件交付物；本周至少完成「选定项目 + 许可证核查表 + 跑通原项目」，改造与留痕可 W14 一并交。**本次五件已一次交齐**（改造深度按要求做到动了源码逻辑，不只是换皮）。

- **选定**：A 档「拼音注音」方向，`mozillazg/python-pinyin`（pypinyin）**0.55.0**
- **为什么选它**：W13 成语接龙全是汉字，缺逐字注音与多音字辨析；pypinyin 提供「自定义词库 / 注音风格切换」两个明确切入点，且改造后的成语注音卡片能直接补进 Capstone 的汉字教学模块（讲义第 280 行「顺手想一句：它能不能补上你 Capstone 的短板」）。

## 启动命令

```bash
# 已安装 pypinyin 0.55.0；若无则：pip install pypinyin==0.55.0
cd week13_小游戏/开源改造

# ① 跑通原项目（未改造的 pypinyin）
python -c "from pypinyin import pinyin, Style; print(pinyin('愚公移山'), pinyin('中心', heteronym=True))"

# ② 跑改造版
python idiom_pinyin.py
```

输出留档：[原项目跑通输出.txt](evidence/原项目跑通输出.txt)、[改造版运行输出.txt](evidence/改造版运行输出.txt)、[改动对照.diff](evidence/改动对照.diff)。

`vendor/pypinyin_core_original.py` 是从安装包复制的 `pypinyin/core.py` **原文（388 行，逐字未改）**，`vendor/LICENSE_pypinyin_MIT.txt` 是随包 `LICENSE.txt`；`idiom_pinyin.py`（472 行）是基于它的改造版，两文件可直接 `git diff --no-index` 对照。

## 9.4 五件交付物

| # | 交付物 | 文件 |
|---|---|---|
| 1 | 可运行（启动命令 + 截图/录屏） | 本 README 启动命令 + [运行记录.md](运行记录.md) + evidence/ 两份真实输出 |
| 2 | 改造说明（≥3 处，改了什么/为什么/哪个文件哪一段） | [改造说明.md](改造说明.md) |
| 3 | 许可证核查表（四列 + 一句话结论） | [许可证核查表.md](许可证核查表.md) |
| 4 | 改动对照（git diff 摘要或前后对比） | [改动对照.diff](evidence/改动对照.diff)（86 行新增 / 2 行删除）+ 运行输出中的行为前后对比 |
| 5 | AI 使用披露 | [改造说明.md](改造说明.md) 末节 |

## 学科价值（对应 9.5 评分维度「谁会用、怎么用」）

- **谁用**：国际中文教师备 HSK3–4 汉字/成语课，学生做课后注音练习。
- **怎么用**：`annotate_idiom()` 给任一成语生成逐字注音卡（本词读音 + 多音字候选 + 尾字），`tone_style_cards()` 切换声调符号 / 数字声调 / 首字母三档做分级练习；`TEACHING_IDIOMS` 与 W13 成语接龙词库同源，可直接给游戏加「注音提示」而不必另建词表。
- **已验证例子**：`愚公移山 → yú gōng yí shān`，`山高水长 → shān gāo shuǐ cháng`；`长` 在 `山高水长` 与 `长驱直入` 中都读 `cháng`，而 `重`/`行` 的多音字候选在原项目跑通输出里可见（讲义强调的多音字难点）。

## 本周范围与下周接续

本周已完成选定、许可证核查、跑通原项目、改造与五件留痕（超出本周最低要求）。W14 可继续的两点：把 `annotate_idiom()` 接进 `subject_game.html` 的「可接词」区做注音提示；核查上游 `pinyin-data` / `phrase-pinyin-data` 的 LICENSE 全文（本机访问 GitHub raw 失败，见核查表「待核验」项）。
