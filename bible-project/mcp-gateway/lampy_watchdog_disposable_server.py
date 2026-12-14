from mcp.server.fastmcp import FastMCP

mcp = FastMCP("disposable-watchdog-test", host="127.0.0.1", port=18765,
              streamable_http_path="/mcp", stateless_http=True)

@mcp.tool()
def harmless_probe() -> str:
    """Disposable, side-effect-free health test tool."""
    return "ok"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
