"""识别与对照。原始转写始终保留，纠错建议只给教师。"""
import json, os, sys, wave, time, re
from pathlib import Path
from functools import lru_cache
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'week13_小游戏'/'开源改造'))
import idiom_pinyin as py



@lru_cache
def model():
    import vosk
    vosk.SetLogLevel(-1)
    return vosk.Model(os.getenv('VOSK_MODEL', str(HERE/'vosk-model-small-cn-0.22')))


def recognize(pcm, rate):
    import vosk
    net = model()
    start = time.monotonic()
    rec = vosk.KaldiRecognizer(net, rate)
    rec.SetWords(True)
    parts = []
    for i in range(0, len(pcm), 8000):
        if rec.AcceptWaveform(pcm[i:i+8000]):
            parts.append(json.loads(rec.Result()))
    parts.append(json.loads(rec.FinalResult()))
    words = [w for part in parts for w in part.get('result', [])]
    return dict(raw=''.join(p['text'].replace(' ', '') for p in parts),
                seconds=round(len(pcm)/rate/2, 2), words=words,
                asr_ms=round(1000*(time.monotonic()-start)))


def example():
    with wave.open(str(HERE/'data/student_speech.wav')) as f:
        assert (f.getnchannels(), f.getsampwidth()) == (1, 2)
        return recognize(f.readframes(f.getnframes()), f.getframerate())


def review(text):
    # 只在周末计划的特定上下文中比较，不全局替换“在”和“教师”。
    cards = []
    for pattern, target in [('看书(在|再)和朋友','再'), ('去(教师|教室)练习','教室')]:
        match = re.search(pattern, text)
        if not match:
            continue
        heard = match[1]
        a, b = [py.annotate_idiom(x)['注音'] for x in (heard, target)]
        label = '符合示例' if heard == target else ('同音待核' if a == b else '回听')
        cards.append(f'{label} · {heard} {a} → {target} {b}')
    return cards


if __name__ == '__main__':
    result = example()
    result['cards'] = review(result['raw'])
    print(json.dumps(result, ensure_ascii=False, indent=2))
