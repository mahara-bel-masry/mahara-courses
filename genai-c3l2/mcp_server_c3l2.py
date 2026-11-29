from mcp.server import MCPServer

mcp = MCPServer("OrderTools")

ORDERS = {"A-1001": {"status": "shipped", "items": 2}, "A-1002": {"status": "packing", "items": 1}}


@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


@mcp.tool()
def get_order_status(order_id: str) -> dict:
    """Return the status of an order by id such as A-1001."""
    return {"order_id": order_id, **ORDERS[order_id]}


if __name__ == "__main__":
    mcp.run()
