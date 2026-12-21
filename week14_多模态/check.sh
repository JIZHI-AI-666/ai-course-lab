#!/bin/bash
set -eu
cd "$(dirname "$0")"
echo 'W09'
(cd ../week09_工具调用 && python3 -c "import tool_agent as t; print(t.calc('35*24'))")
echo 'W11'
(cd ../week11_智能体 && python3 -m unittest -q)
echo 'W12'
(cd ../week12_低代码 && python3 -c 'from subject_tutor import pick_emotion; print([pick_emotion(x) for x in ("喜欢学习有进步","但是","太难。")])')
echo 'W13'
python3 ../week13_小游戏/开源改造/idiom_pinyin.py
echo 'W14'
python3 -m unittest -v test_lesson
