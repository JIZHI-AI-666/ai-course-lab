"""通过真实 stdio MCP 握手发现工具并验证正常、空集与未知词返回。"""
import asyncio
import json
import sys
from pathlib import Path
from datetime import datetime, timezone
from importlib.metadata import version
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    here = Path(__file__).resolve().parent
    config = {'command': sys.executable, 'args': [str(here / 'hsk_mcp_server.py')]}
    evidence = {'time': datetime.now(timezone.utc).isoformat(), 'python': sys.version,
                'mcp_version': version('mcp'), 'client': 'Python MCP SDK / demo_client.py',
                'config': config, 'calls': []}
    async with stdio_client(StdioServerParameters(**config)) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            evidence['tools'] = [t.model_dump(by_alias=True, exclude_none=True) for t in tools]
            names = [t.name for t in tools]
            print('工具列表:', names)
            assert set(names) == {'hsk_level', 'list_by_level', 'count_by_level'}
            cases = [('hsk_level', {'word':'把'}, '把 -> 3 级'),
                     ('list_by_level', {'level':'1'}, '该等级暂无词汇'),
                     ('list_by_level', {'level':'4'}, '把字句、商量、感动、坚持'),
                     ('count_by_level', {'level':'4'}, '4'),
                     ('count_by_level', {'level':'1'}, '0'),
                     ('count_by_level', {'level':' 4 '}, '4'),
                     ('hsk_level', {'word':'不存在的词'}, '未找到 不存在的词')]
            for name, args, expected in cases:
                result = await session.call_tool(name, args)
                raw = result.model_dump(by_alias=True, exclude_none=True)
                assert not raw.get('isError', raw.get('is_error', False)), raw
                text = '\n'.join(c.text for c in result.content if c.type == 'text')
                assert text == expected, (name, text, expected)
                evidence['calls'].append({'tool': name, 'arguments': args, 'response': raw, 'passed': True})
                print(name, json.dumps(args,ensure_ascii=False), '=>', text)
    (here/'evidence'/'mcp_run.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
    (here/'evidence'/'client_config.actual.json').write_text(json.dumps({'mcpServers':{'hsk-tools':config}},ensure_ascii=False,indent=2)+'\n')
    print('PASS: 3 个工具发现，7 个真实协议调用；配置及完整返回已保存。')

if __name__ == '__main__':
    asyncio.run(main())
