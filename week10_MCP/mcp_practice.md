# 实验 3 MCP 与工具生态

## 环境与客户端配置

实验日期：2026-11-23。macOS，Python 3.12.2，MCP 2.3.0。客户端为本目录 `demo_client.py`，使用 Python MCP SDK 的 `ClientSession` 与 `stdio_client`，无需图形客户端或模型密钥。

安装：`python -m pip install -r week10_MCP/requirements.txt`。实际验证导入 `from mcp.server import MCPServer` 成功。服务端保留 1.x/2.x 兼容导入。

本次实际配置原文（路径仅在本机有效，其他机器由 demo_client.py 根据解释器与脚本位置自动生成）：

```json
{
  "mcpServers": {
    "hsk-tools": {
      "command": "/Users/guodong/Documents/Codex/2026-11-22/new-chat/outputs/第十周预习/课程代码/.venv/bin/python",
      "args": [
        "/Users/guodong/Documents/Codex/2026-10-12/ni/work/ai-course-lab/week10_MCP/hsk_mcp_server.py"
      ]
    }
  }
}
```

客户端通过 `sys.executable` 使用同一解释器，将服务端作为子进程启动，依次 initialize → list_tools → call_tool；退出时关闭子进程。实际配置来源见 [配置文件](evidence/client_config.actual.json)。

复现：在仓库根目录执行 `python week10_MCP/demo_client.py`。单独执行 `python week10_MCP/hsk_mcp_server.py` 时等待连接是正常现象。

## 工具调用证据

以下为真实协议运行结果，不是直接调用 Python 函数：

```text
工具列表: ['hsk_level', 'list_by_level', 'count_by_level']
hsk_level {"word": "把"} => 把 -> 3 级
list_by_level {"level": "1"} => 该等级暂无词汇
list_by_level {"level": "4"} => 把字句、商量、感动、坚持
count_by_level {"level": "4"} => 4
count_by_level {"level": "1"} => 0
count_by_level {"level": " 4 "} => 4
hsk_level {"word": "不存在的词"} => 未找到 不存在的词
PASS: 3 个工具发现，7 个真实协议调用；配置及完整返回已保存。
```

[完整结构化证据与参数 schema](evidence/mcp_run.json) · [原始日志](evidence/mcp_run.txt) · [日志图片](evidence/mcp_run.png)

图片是原始日志的排版副本，不是终端原生截图。若按课堂要求提交原生截图，应运行客户端后截图。

三个工具均有装饰器、类型注解与 docstring。`hsk_level` 的 schema 明确规定必填 `word` 为字符串，客户端通过工具发现获知这一点。词库是本课程示例，并非完整官方词库。

## 三者辨析（三句话）

1. Function Calling 是模型侧机制，解决模型点名工具并生成参数的问题。
2. MCP 是工具侧协议，解决工具被标准化发现和调用的问题。
3. 普通 API 调用是程序侧直连，由代码按接口规则请求服务，不要求模型决策参与。

三者可组合：模型决定要查等级，应用通过 MCP 调用工具，工具内部也可调用 API。MCP 不是模型压缩或量化。

## 作业 2 新增 count_by_level

输入：`level: str`，如 `"4"`；输出：`int`，为 CSV 中该等级词条数。去除参数首尾空白，未收录等级返回 0，不改动词表，不读其他文件、不发网络请求。

已通过客户端验证它出现在三工具列表中，并验证 4 级返回 4、1 级返回 0、带空格等级返回 4。计数口径是词条行数，不是全国 HSK 词数。

## 复盘

stdio 的“挂起”等待是正常服务状态；是否工作应进一步通过握手和工具调用验证。2.x 的结果字段与旧版有差异，证据采用 `model_dump(by_alias=True)` 保留协议字段。空等级与未知词均得到明确返回。

本次由 AI 协助实现与整理，记录只引用实际运行结果；未虚构课堂互查、原生截图或模型审批。
