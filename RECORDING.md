# Recording the #9853 evidence

End-to-end recipe to produce the screen recording Oz asked for on
[warpdotdev/warp#9853](https://github.com/warpdotdev/warp/pull/9853):
"a fresh conversation can see and use context from a globally configured
file-based MCP server."

State at start of these steps (already done):
- ✅ This `proof-mcp` server exists locally with a working `whoami` tool.
- ✅ `~/.warp/.mcp.json` references `proof-mcp` (existing config saved to
  `~/.warp/.mcp.json.bak-9853`).
- ✅ Fix branch checked out at `~/personal/warp`:
  `david/9111-mcp-global-server-visible-in-fresh-conversation`.
- ✅ Fresh debug binary at `~/personal/warp/target/debug/warp` (built
  2026-05-18).
- ✅ `warp-taper main` includes `scripts/prime-warp-oss-auth.sh`
  (PR #18, merged).

## 1. Prime warp-oss auth

```sh
cd ~/personal/warp-taper
scripts/prime-warp-oss-auth.sh
```

This copies your `dev.warp.Warp-Stable` keychain entry to
`dev.warp.WarpOss` so warp-oss boots logged-in.

## 2. Launch warp-oss from the fix-branch debug binary

```sh
~/personal/warp/target/debug/warp &
```

(Or run it from a separate terminal so this window stays free.)

Wait until the UI is up. **Do not run any terminal command in the new
Warp window.** This is the critical setup: the bug only reproduces when
the active session has no completed blocks, so `cwd` is `None` in the
agent's request path.

## 3. Verify proof-mcp is connected (one screenshot's worth)

`Cmd+,` → AI → MCP Servers. Confirm `proof-mcp` is listed and
"Connected." Take a screenshot — this is half of the evidence.

If it's not connected, the venv path in `~/.warp/.mcp.json` may need
adjusting. Check `~/Library/Group Containers/2BBY89MBSN.dev.warp/Library/Application Support/dev.warp.WarpOss/logs/`
for spawn errors.

## 4. Start recording

From a *different* terminal (not the new Warp window):

```sh
cd ~/personal/warp-taper
DURATION_S=20 PROC_NAME=warp scripts/record-warp.sh
```

(Use `PROC_NAME=warp-oss` if `pgrep` can't find the process under the
default name. Test with `osascript -e 'tell application "System Events" to id of front window of (first process whose name is "warp")'` first.)

The script counts down 3 seconds, then captures the Warp window for 20
seconds and exits. Output lands at
`~/personal/warp-taper/docs/sample-tape/master.mov`.

## 5. During the 20-second window, demonstrate end-to-end

1. Open the agent panel (`Cmd+I` or via Command Palette).
2. Type a prompt that exercises the tool, e.g.:

   > Call the `whoami` tool from the `proof-mcp` MCP server and tell me
   > what it returned.

3. Send the message. The agent should:
   - List `proof-mcp` as available (this is the data the fix unlocks).
   - Call `whoami`.
   - Report back `proof-mcp:warp#9853:david-engelmann`.

The unique identifier in the tool's return value is what proves the
agent really invoked *this* server (no built-in tool can produce that
string).

## 6. Convert .mov to GIF (handled by Claude after you hand off the path)

The recording stays as `.mov`. To get an inline-embeddable GIF for the
PR comment:

```sh
cd ~/personal/warp-taper
swift scripts/mov-to-mp4.swift docs/sample-tape/master.mov /tmp/9853.mp4
swift scripts/mp4-to-gif.swift /tmp/9853.mp4 /tmp/9853.gif 5 720
```

(5 fps, max width 720pt — adjust if the GIF is too large for GitHub's
25 MB attachment cap.)

## 7. Restore your original ~/.warp/.mcp.json

```sh
mv ~/.warp/.mcp.json.bak-9853 ~/.warp/.mcp.json
```

(Only after recording. Optional: keep `proof-mcp` wired up for future
reproductions of the same class of bug.)
