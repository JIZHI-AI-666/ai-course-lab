"""在固定本地模型上验证助手，禁用云端兜底。"""
import json
import os
from pathlib import Path
import sys
from unittest.mock import patch

if __name__ == '__main__':
    os.environ.update(LOCAL_BASE_URL='http://127.0.0.1:11434',LOCAL_MODEL='qwen2.5:1.5b',
                      EMBED_MODEL='nomic-embed-text')
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'week08_助手v1.0'))
    import assistant_v1 as bot
    with patch.object(bot.llm.api,'ask',side_effect=AssertionError('云端已禁用')):
        r=bot.answer_details('四级累计词汇和新增词汇各有多少？')
        assert r['actual_engine']=='local' and r['sources']
        print(json.dumps({k:r[k] for k in ('model','question','raw_answer','citation_warning','answer')}
                         |dict(sources=[s['chunk_id'] for s in r['sources']]),ensure_ascii=False,indent=2))
