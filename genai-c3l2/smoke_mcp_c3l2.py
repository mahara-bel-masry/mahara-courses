import asyncio, json, sys, importlib.metadata as md
from mcp import Client, StdioServerParameters

SERVER = StdioServerParameters(command=sys.executable, args=["smoke/mcp_server_c3l2.py"])


def show(label, r):
    print(f"{label}: is_error={r.is_error} structured={json.dumps(r.structured_content, sort_keys=True)} text={[getattr(c, 'text', None) for c in r.content]}")


async def main():
    print(f"mcp {md.version('mcp')}")
    async with Client(SERVER) as c:
        print("server_info:", c.server_info.name if c.server_info else None)
        print("protocol_version:", c.protocol_version)
        tools = await c.list_tools()
        for t in tools.tools:
            print("tool:", t.name, "|", t.description, "|", json.dumps(t.input_schema, sort_keys=True))
        show("add_numbers(17, 25)", await c.call_tool("add_numbers", {"a": 17, "b": 25}))
        show("get_order_status(A-1001)", await c.call_tool("get_order_status", {"order_id": "A-1001"}))
        show("get_order_status(A-9999)", await c.call_tool("get_order_status", {"order_id": "A-9999"}))
        try:
            r = await c.call_tool("add_numbers", {"a": "3", "b": 4})
            show("add_numbers('3', 4)", r)
        except Exception as e:
            print("add_numbers('3', 4) raised:", type(e).__name__, str(e)[:200])
        try:
            r = await c.call_tool("no_such_tool", {})
            show("no_such_tool", r)
        except Exception as e:
            print("no_such_tool raised:", type(e).__name__, str(e)[:200])


asyncio.run(main())
