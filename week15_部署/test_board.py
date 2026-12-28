import json
import unittest
from http.client import HTTPConnection
from board import Screen


class Projection(unittest.TestCase):
    def test_scope(self):
        for host in ('0.0.0.0','8.8.8.8','::','localhost'):
            with self.assertRaises(ValueError):
                Screen(host)

    def test_projection(self):
        screen = Screen()
        self.addCleanup(screen.stop)
        def request(token):
            client = HTTPConnection(*screen.server.server_address,timeout=2)
            try:
                client.request('GET','/state',headers={'Authorization':'Bearer '+token})
                response=client.getresponse()
                return response.status,response.read().decode()
            finally:
                client.close()
        for token in ('','wrong'):
            self.assertEqual(request(token)[0],403)
        rows=[dict(essay='学生原文',form='结构齐全',fact='否定含义待核',note='批注')]
        screen.update('课文',rows)
        screen.update('课文',rows)
        self.assertEqual(json.loads(request(screen.token)[1]),
                         dict(seq=1,round=1,form='结构齐全',fact='否定含义待核',previous=''))
        screen.update('课文',rows+[dict(form='原文',fact='私人信息')])
        self.assertEqual(json.loads(request(screen.token)[1]),
                         dict(seq=2,round=2,form='待复核',fact='待复核',previous='否定含义待核'))
        screen.update('第二课',[])
        self.assertEqual(json.loads(request(screen.token)[1]),dict(seq=3,round=0))
        screen.until=0
        self.assertEqual(request(screen.token)[0],410)
        screen.stop()
        self.assertFalse(screen.active())
