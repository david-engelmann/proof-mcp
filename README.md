# proof-mcp

The smallest MCP server that's still real. Used as evidence for
[warpdotdev/warp#9853](https://github.com/warpdotdev/warp/pull/9853) — a fix
that lets the Warp agent see globally-configured MCP servers
(`~/.warp/.mcp.json`) in a brand-new conversation, before any terminal
command has been run.

The server exposes one tool, `whoami`, that returns a fixed identifier.
A reviewer watching the recorded session can verify the agent really
invoked this server (and not e.g. a built-in tool with a similar name).

## Setup

```sh
git clone <this repo> ~/personal/proof-mcp
cd ~/personal/proof-mcp
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Smoke test the server boots and speaks MCP over stdio:

```sh
.venv/bin/python server.py
# (process waits on stdin for JSON-RPC frames; Ctrl-C to exit)
```

## Wire into Warp

Add this entry to `~/.warp/.mcp.json` (create the file if missing):

```json
{
  "proof-mcp": {
    "command": "/Users/<you>/personal/proof-mcp/.venv/bin/python",
    "args": ["/Users/<you>/personal/proof-mcp/server.py"],
    "env": {},
    "start_on_launch": true,
    "working_directory": null
  }
}
```

Restart Warp. The server should appear in Settings → AI → MCP Servers as
`proof-mcp` (connected).

## Reproducing warp#9853

On `master` (pre-fix): open a **fresh** agent conversation before running
any command in any block. Ask the agent to call the `whoami` tool from
`proof-mcp`. The agent reports the tool isn't available — because
`MCPContext` is built from `RequestParams::new`, whose
`file_based_servers` branch was previously gated on `cwd.is_some()`. A
fresh conversation has no completed blocks → no cwd → no global servers
make it into the request.

On the fix branch
(`david/9111-mcp-global-server-visible-in-fresh-conversation`): same
gesture. The agent sees `proof-mcp`, calls `whoami`, and reports back
`proof-mcp:warp#9853:david-engelmann`.

## License

MIT.
