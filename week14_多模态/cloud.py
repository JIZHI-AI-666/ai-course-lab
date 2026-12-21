"""只提交固定教学素材。云端语音可选，用独立的服务密钥。"""
import base64, json, os, sys, wave
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from lesson import HERE, example, review
sys.path.insert(0, str(HERE.parent/'week06_双引擎'))
from llm import APIEngine


def run():
    out = HERE/'evidence'
    engine = APIEngine(model='deepseek-flash', base_url='https://api.deepseek.com/v1')
    engine._ensure_client()
    image = base64.b64encode((HERE/'data/pic1.jpg').read_bytes()).decode()
    prompt = '根据图中三个时间、活动和地点，出一道国际中文看图写话题，要求使用先、再、最后。附恰好三条具体评分要点，列出核对答案。限200字，纯文本。'
    response = engine.client.chat.completions.create(
        model=engine.model, messages=[dict(role='user', content=[
            dict(type='text', text=prompt),
            dict(type='image_url', image_url=dict(url='data:image/jpeg;base64,'+image))])],
        extra_body={'thinking': {'type':'disabled'}}, max_tokens=600)
    record = dict(model=response.model, prompt=prompt, task=response.choices[0].message.content)
    print(record, flush=True)
    audio = HERE/'data/student_speech.wav'
    if '--voice' in sys.argv:
        voice = OpenAI(api_key=os.environ['OPENAI_API_KEY'])
        with audio.open('rb') as f:
            raw = voice.audio.transcriptions.create(model='whisper-1', file=f).text
        record['asr'] = 'whisper-1'
    else:
        raw = example()['raw']
        record['asr'] = 'vosk-model-small-cn-0.22'
    record['raw'] = raw
    record['cards'] = review(raw)
    request = ('只用两句共80字以内给学习者流利度反馈。先谈语篇衔接，再给分句复述建议。'
               '转写可能有在/再、教师/教室的误识。不能据此判断发音、停顿或真实语速。转写：'+raw)
    record['feedback'] = engine.ask(request, temperature=0.2, max_tokens=1200)
    if not record['feedback']:
        raise RuntimeError('点评为空')
    print(record['feedback'])
    dest = out/'cloud.json'
    if '--voice' in sys.argv:
        voice.audio.speech.create(model='tts-1',voice='alloy',input=record['feedback'],
                                  response_format='wav').stream_to_file(out/'cloud.wav')
        dest = out/'cloud_voice.json'
    dest.write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n')


if __name__ == '__main__':
    run()
