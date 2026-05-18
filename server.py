"""Minimum stdio MCP server used as a fixture for warp-oss reproductions.

Used as evidence for warpdotdev/warp#9853 to demonstrate that a globally
configured MCP server (~/.warp/.mcp.json) is visible to the Warp agent in
a fresh conversation, before any terminal command has been run.

Exposes one tool, `whoami`, which returns a fixed identifier so a
reviewer watching the recorded session can verify the agent really
invoked this server (and not e.g. a built-in tool with a similar name).
"""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("proof-mcp")


@mcp.tool()
def whoami() -> str:
    """Return a fixed identifier proving this MCP server's tool ran."""
    return "proof-mcp:warp#9853:david-engelmann"


if __name__ == "__main__":
    mcp.run()
