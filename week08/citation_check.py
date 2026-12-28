"""核对当前检索片段编号，不对答案真伪打分。"""
import re


def check(text, valid):
    cited = set(re.findall(r'\[S[0-9]+\]', text))
    unknown = sorted(cited.difference(valid))
    if unknown:
        return '引用编号不在本轮资料中，请人工核对 '+'、'.join(unknown)
    if not cited:
        return '本次回答未引用任何检索片段，请人工核对。'
    return ''


if __name__ == '__main__':
    import json
    from pathlib import Path
    path = Path(__file__).resolve().parents[1]/'week08_助手v1.0/evidence/demo_run_20261109.json'
    records = json.loads(path.read_text(encoding='utf-8'))
    assert check('无依据', ['[S1]'])
    assert check('结论[S1][S7]', ['[S1]']).endswith('[S7]')
    assert not check('结论[S2]', ['[S1]', '[S2]'])
    for i,r in enumerate(records,1):
        note = check(r['answer'], [s['citation'] for s in r['sources']]) if r['use_rag'] else '纯对话，跳过'
        print(i, r['question'], note or '编号存在，仍需核对原文')
