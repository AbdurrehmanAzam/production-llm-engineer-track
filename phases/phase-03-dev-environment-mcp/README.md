# Phase 3 · Dev environment, Linux, SSH, MCP

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 15 | 1.25 | MCP server with 3 typed tools works inside a client |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 3](../../docs/roadmap-v2.md#phase-3--dev-environment-linux-ssh-and-mcp). Evidence in the repo today: no MCP server code in the repo, only empty folders.

Set up the tools every later phase assumes, then ship a Model Context Protocol (MCP) server: MCP is the standard way to connect LLMs to tools and data, and a working server in your portfolio is an immediate differentiator. About 15 hours over 1.25 weeks. Tools: Linux CLI, SSH, WSL2, VS Code, the MCP Python SDK.

> **Check the date on every MCP tutorial.** The latest MCP specification (2026-07-28) is stateless: each request carries the protocol version and capabilities, and a client finds a server's features with `server/discover`. Tutorials written for 2025 show an `initialize` handshake. Follow the SDK version you install, not the tutorial's code.

**Lab.** Build an MCP server with `uv add "mcp[cli]"`. Expose 3 tools: (1) search a local folder by filename pattern, (2) read the schema of a SQLite database, (3) query a public weather API that needs no key. Connect it to a client and check that all three tools run and return typed responses. Use a client you already have (Cursor or Claude Desktop), or write a short Python client with the SDK. Primer: tools 1 and 2 need only the standard library (pathlib for the folder search, and the built-in sqlite3 module querying sqlite\_master for the schema), and tool 3 is one HTTP GET with a library such as httpx. Look each one up in its docs: each is a few lines, and Phase 5 teaches SQLite and HTTP requests properly.

**Gate (about 1 hour).** The server starts from a clean clone with `uv run`; its three tools appear in a client and return typed results; you have generated an SSH key, added it to GitHub and pushed over SSH; and you can use `cd`, `ls`, `mkdir`, `chmod`, `grep`, `sed`, `awk`, pipes and redirects without looking them up.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| 3.1 Linux command line (2 days) | `3.1-linux` (WSL setup notes in `3.1-linux/wsl2-setup`) |
| 3.2 SSH (1 day) | `3.2-ssh` |
| 3.3 Model Context Protocol (4 days) | `3.3-mcp` |

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`
- [ ] MCP server committed under `3.3-mcp` and started from a clean clone with `uv run`
- [ ] SSH key added to GitHub and a push done over SSH

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
