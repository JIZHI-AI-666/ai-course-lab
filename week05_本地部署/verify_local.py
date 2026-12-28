"""限定本进程的 Python socket 连接，只准访问本机 Ollama。无云端回退。"""
import json
import sys
import urllib.request

if __name__ == '__main__':
    destinations = []
    def restrict(event, args):
        if event == 'socket.connect':
            if args[1] != ('127.0.0.1',11434):
                raise PermissionError('只允许本机 Ollama')
            destinations.append(args[1])
    sys.addaudithook(restrict)
    http = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    def query(endpoint, data=None):
        body=json.dumps(data).encode() if data else None
        req=urllib.request.Request('http://127.0.0.1:11434/api/'+endpoint,body,
                                   {'Content-Type':'application/json'})
        with http.open(req,timeout=90) as response:
            return json.load(response)
    model='qwen2.5:1.5b'
    assert any(m['name']==model for m in query('tags')['models'])
    question='请用因为和所以造一句关于下雨的例句，只写一句。'
    result=query('generate',dict(model=model,prompt=question,stream=False,
                                 options=dict(temperature=0,num_predict=80)))
    assert result['response'].strip()
    print(json.dumps(dict(model=model,question=question,answer=result['response'],
                          connections=destinations),ensure_ascii=False,indent=2))
