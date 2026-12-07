"""复现脚本：OpenAIModel 指向自部署端点时不传 api_key 会在初始化阶段崩溃。

在 smolagents 1.26.0 与 main 分支（1.27.0.dev0）上均复现。
用法：
    python repro_openai_local_no_key.py
预期：场景 A 失败，场景 B 成功，场景 C 显示同类类别的处理方式。
"""

from smolagents import OpenAIModel

LOCAL_BASE = "http://localhost:11434/v1"


def scenario_a():
    """不传 api_key —— 自部署服务（Ollama / vLLM / llama.cpp）根本不需要 key。"""
    print("场景 A：OpenAIModel(model_id=..., api_base=...)  # 不传 api_key")
    try:
        model = OpenAIModel(model_id="qwen2.5:1.5b", api_base=LOCAL_BASE)
    except Exception as exc:  # noqa: BLE001
        # 1.26.0 在 __init__ 末尾就调用 create_client()，异常在构造阶段抛出。
        print(f"  构造/初始化失败：{type(exc).__name__}: {exc}")
        return False
    print("  构造成功，client_kwargs =", model.client_kwargs)
    try:
        model.create_client()
    except Exception as exc:  # noqa: BLE001
        print(f"  create_client() 失败：{type(exc).__name__}: {exc}")
        return False
    print("  create_client() 成功")
    return True


def scenario_b():
    """传一个占位 key —— 这是目前唯一可行的绕法。"""
    print("场景 B：OpenAIModel(..., api_key='local')  # 占位")
    try:
        model = OpenAIModel(model_id="qwen2.5:1.5b", api_base=LOCAL_BASE, api_key="local")
    except Exception as exc:  # noqa: BLE001
        print(f"  构造/初始化失败：{type(exc).__name__}: {exc}")
        return False
    try:
        client = model.create_client()
    except Exception as exc:  # noqa: BLE001
        print(f"  create_client() 失败：{type(exc).__name__}: {exc}")
        return False
    print(f"  create_client() 成功：{type(client).__name__}")
    return True


def scenario_c():
    """对照：面向自部署端点的专用类根本不要求 api_key。

    VLLMModel 是 smolagents 自带的自部署模型类，它的 __init__ 压根没有
    api_key 参数——说明「本地端点不需要密钥」在上游是既定设计，
    只是 OpenAIModel 这条通用路径没有对齐。
    """
    print("场景 C：对照 —— 面向自部署端点的 VLLMModel 根本没有 api_key 参数")
    import inspect

    from smolagents.models import VLLMModel

    params = list(inspect.signature(VLLMModel.__init__).parameters)
    print("  VLLMModel.__init__ 参数 =", params)
    print("  含 api_key？", "api_key" in params)


if __name__ == "__main__":
    ok_a = scenario_a()
    ok_b = scenario_b()
    scenario_c()
    print()
    print(f"结论：场景 A {'失败' if not ok_a else '成功'}、场景 B {'成功' if ok_b else '失败'}。")
    print("自部署端点不需要密钥，OpenAIModel 却强制要求 api_key 存在。")
