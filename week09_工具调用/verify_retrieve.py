"""从注册表调用真实检索，另用本机小模型测试自主选工具。"""
import json
import os

os.environ.update(DEEPSEEK_BASE_URL='http://127.0.0.1:11434/v1', DEEPSEEK_MODEL='qwen2.5:1.5b',
                  LOCAL_BASE_URL='http://127.0.0.1:11434', EMBED_MODEL='nomic-embed-text')
import tool_agent as agent
import rag_qa

if __name__ == '__main__':
    tool = agent.TOOLS['retrieve']
    for bad in [('', 2), ('词汇', 0), ('词汇', 4), ('词汇', True)]:
        try:
            tool(*bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    q = '四级累计词汇量和本级新增词汇量分别是多少？'
    context = tool(q)
    assert '3245' in context and '1000' in context and '[S1]' in context
    assert rag_qa.get_store() is rag_qa.get_store()
    answer, trace = agent.run('请查阅 GF 0025—2021 等级标准，' + q)
    print(json.dumps(dict(question=q, evidence=context, store_reused=True, invalid_rejected=4,
                          model=agent.MODEL, answer=answer, trace=trace), ensure_ascii=False, indent=2))
