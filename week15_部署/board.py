"""短时匿名投屏。教师工作台仍然仅监听本机。"""
import ipaddress
import json
import secrets
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def private(ip):
    return any(ipaddress.ip_address(ip) in ipaddress.ip_network(net)
               for net in ('10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16'))


def interfaces():
    result = ['127.0.0.1']
    try:
        for ip in socket.gethostbyname_ex(socket.gethostname())[2]:
            if private(ip) and ip not in result:
                result.append(ip)
    except OSError:
        pass
    return result


class Screen:
    def __init__(self, host='127.0.0.1', ttl=900):
        if host != '127.0.0.1' and not private(host):
            raise ValueError('仅允许本机或私有局域网 IPv4 地址')
        self.token = secrets.token_urlsafe(18)
        self.lock = threading.Lock()
        self.data = {'seq': 0, 'round': 0}
        self.until = time.monotonic()+ttl
        self.closed = False
        self.bound = None
        screen = self
        html = Path(__file__).with_name('board.html').read_bytes()

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def do_GET(self):
                if self.path == '/':
                    return self.reply(200, 'text/html', html)
                if self.path != '/state':
                    return self.reply(404)
                if not secrets.compare_digest(self.headers.get('Authorization','').encode(),
                                              ('Bearer '+screen.token).encode()):
                    return self.reply(403)
                with screen.lock:
                    if not screen.active():
                        return self.reply(410)
                    body = json.dumps(screen.data, ensure_ascii=False).encode()
                self.reply(200, 'application/json', body)

            def reply(self, code, mime='text/plain', body=b''):
                self.send_response(code)
                self.send_header('Cache-Control','no-store')
                self.send_header('Referrer-Policy','no-referrer')
                self.send_header('X-Frame-Options','DENY')
                self.send_header('Content-Type', mime+'; charset=utf-8')
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        self.server = ThreadingHTTPServer((host, 0), Handler)
        self.url = f'http://{host}:{self.server.server_port}/#{self.token}'
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.timer = threading.Timer(ttl, self.stop)
        self.timer.daemon = True
        self.timer.start()

    def active(self):
        return not self.closed and time.monotonic() < self.until

    def update(self, group, rows):
        with self.lock:
            if not self.active():
                return
            # 只传程序产生的分类标签和轮次。换课或换等级时清空旧状态。
            current = {'round': len(rows)}
            if rows:
                forms = {'内容不足','分句不完整','结构齐全','目标句式未齐','顺序待调整'}
                facts = {'因果顺序待核','否定含义待核','找到相关原句','未找到依据','证据不足'}
                def label(row, field, allowed):
                    value = row.get(field)
                    return value if value in allowed else '待复核'
                current.update(form=label(rows[-1],'form',forms), fact=label(rows[-1],'fact',facts),
                               previous=label(rows[-2],'fact',facts) if len(rows)>1 else '')
            if group == self.bound and current == {k:v for k,v in self.data.items() if k!='seq'}:
                return
            self.bound = group
            self.data = dict(current, seq=self.data['seq']+1)

    def stop(self):
        with self.lock:
            if self.closed:
                return
            self.closed = True
            self.data = {}
        self.timer.cancel()
        self.server.shutdown()
        self.server.server_close()
