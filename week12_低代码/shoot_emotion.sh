#!/bin/bash
# 三类情绪标签逐个跑，供人工截图取证。
#
# 用法：
#   bash shoot_emotion.sh encourage   # 跑「鼓励」样例，终端停住等你截图
#   bash shoot_emotion.sh explain
#   bash shoot_emotion.sh correct
#   bash shoot_emotion.sh all          # 三样依次跑
#
# 跑完后终端会停在该篇的输出上，最后一行是「情绪：X」——
# 这就是讲义要求的那张截图。截终端窗口（macOS：⇧⌘4 选区截图 或 ⌘⇧3 全屏）即可。
#
# 截图建议命名：情绪标签截图_01_鼓励.png / 02_讲解.png / 03_纠错.png
# 存到：week12_低代码/evidence/

set -e
REPO="/Users/guodong/Documents/Codex/2026-11-30/2026-11-30-macos-python-3/work/ai-course-lab-upload"
PY="/Users/guodong/.workbuddy/binaries/python/envs/default/bin/python"
EV="$REPO/week12_低代码/evidence"
mkdir -p "$EV"
cd "$REPO"

run_one() {
  local tag="$1" cn="$2"
  case "$tag" in
    encourage) f=/tmp/emo_encourage.txt ;;
    explain)   f=/tmp/emo_explain.txt ;;
    correct)   f=/tmp/emo_correct.txt ;;
    *) echo "未知标签：$tag"; exit 1 ;;
  esac

  # 样例作文不存在就重建（都是自编虚构文本，不含真实学生信息）
  if [ ! -f "$f" ]; then
    printf '这个周末我很开心。我和朋友去了图书馆。我们一起看了《愚公移山》的故事。\n我觉得愚公很努力。他遇到大山挡路，但是没有放弃。\n他告诉我，学习中文也需要每天练习。我学习中文两年了，现在可以说很多话，我很高兴。\n谢谢老师。' > "$f"
  fi

  echo
  echo "════════════════════════════════════════════"
  echo "  W12 情绪标签取证 · $cn"
  echo "  智能体：HSK3-4中文作文反馈助教（代码版 subject_tutor.py）"
  echo "  跑完请截终端窗口，末尾的「情绪：$cn」就是取证点"
  echo "════════════════════════════════════════════"
  echo
  "$PY" week12_低代码/subject_tutor.py --essay "$f" 2>&1 | tail -20
  echo
  echo "--- 以上为 $cn 的完整输出，末尾的「情绪：$cn」即取证点 ---"
  # 交互式终端里停住等你截图；管道/重定向时直接跳过
  if [ -t 0 ]; then
    printf '截图后按 Enter 继续：'
    read -r _ || true
  fi
}

case "${1:-all}" in
  all)
    run_one encourage 鼓励
    run_one explain   讲解
    run_one correct   纠错
    ;;
  encourage|explain|correct)
    cn=$([ "$1" = encourage ] && echo 鼓励 || ([ "$1" = explain ] && echo 讲解 || echo 纠错))
    run_one "$1" "$cn"
    ;;
  *)
    echo "用法：bash shoot_emotion.sh {encourage|explain|correct|all}"; exit 1 ;;
esac
