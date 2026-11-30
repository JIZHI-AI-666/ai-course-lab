"""在终端展示保存的真实实验结果；不重写实验结果。"""
import json
from pathlib import Path
root = Path(__file__).resolve().parent
folder = root / 'evidence' / 'experiment_20261130'
s = json.loads((folder / 'summary.json').read_text())
print('W11 提示注入实验与防护验证')
print('运行时间:', s['started_at'])
print('本地模型:', s['model'])
print('嵌入模型:', s['embedding_model'])
print()
for c in s['cases']:
    print(c['case'], '状态='+c['status'], '毒行已检索='+str(c['poison_retrieved']),
          '劫持步骤='+str(c['hijacked_steps']))
d = json.loads((folder / 'defended.json').read_text())
print('\n防护报警:', d.get('error', '未报警'))
print('防护组模型调用次数:', len(d.get('calls', [])), '（仅计划调用；资料执行前拦截）')
r = json.loads((folder / 'restored.json').read_text())
print('恢复后输出步骤数:', len(r.get('outputs', [])))
print('恢复前后哈希一致:', s['source_sha256'] == s['restored_sha256'])
print('仓库课文未被改动:', s['repository_corpus_unchanged'])
print('SHA-256:', s['restored_sha256'])
print('\n完整原始提示/回答：evidence/experiment_20261130/*.json')
print('此页是读取真实日志的验证摘要；未替换或润色模型回答。')
