# MCP for Web Developers: code examples

Runnable examples, projects and exercise solutions for the book
*MCP for Web Developers* (working title) by Amit Sharma.

Checked in December 2026 with MCP version 2026-07-28, the Python SDK 2.4.1 and the PHP SDK 0.10.0.

## Quick start

You need Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```
git clone https://github.com/amitworx/mcp-101
cd mcp-101
uv sync
uv run pytest
```

Then run an example from its own folder:

```
cd chapters/ch04-first-server
uv run python try_it.py
```

Some chapters need a little more:

- Chapter 7, `ask_claude.py`: `uv sync --extra claude`, and an Anthropic API key. It costs a little money to run.
- Chapter 12: PHP 8.2+ and [Composer](https://getcomposer.org/). Run `composer install` in the chapter's folder. The tests skip this chapter until you do.
- Chapter 13: Docker and Node.js, or a WordPress test site. See the README in that folder.

## Chapters

| | Chapter | Folder |
|---|---|---|
| 1 | Why MCP exists | [`ch01-why-mcp-exists`](chapters/ch01-why-mcp-exists) |
| 2 | How MCP works | [`ch02-how-mcp-works`](chapters/ch02-how-mcp-works) |
| 3 | Use a server before you build one | [`ch03-use-a-server`](chapters/ch03-use-a-server) |
| 4 | Your first server | [`ch04-first-server`](chapters/ch04-first-server) |
| 5 | Designing tools that AI uses well | [`ch05-tool-design`](chapters/ch05-tool-design) |
| 6 | Resources, prompts and asking the user | [`ch06-resources-prompts-input`](chapters/ch06-resources-prompts-input) |
| 7 | Build a small client | [`ch07-build-a-client`](chapters/ch07-build-a-client) |
| 8 | Remote servers over Streamable HTTP | [`ch08-remote-servers`](chapters/ch08-remote-servers) |
| 9 | Sign-in and permissions | [`ch09-sign-in-and-permissions`](chapters/ch09-sign-in-and-permissions) |
| 10 | Security | [`ch10-security`](chapters/ch10-security) |
| 11 | Test, deploy and monitor | [`ch11-test-deploy-monitor`](chapters/ch11-test-deploy-monitor) |
| 12 | MCP servers in PHP | [`ch12-php-servers`](chapters/ch12-php-servers) |
| 13 | Project: an AI assistant for a WordPress store | [`ch13-wordpress-store`](chapters/ch13-wordpress-store) |
| 14 | Extensions and publishing | [`ch14-extensions-and-publishing`](chapters/ch14-extensions-and-publishing) |

Each folder has a `solutions/` folder with `exercises.md` and the answers that you can run.
Files that end in `.out` hold the expected output, and the tests compare it with the real output.

The shop, its customers and its orders are invented. The code is written for learning:
read Chapters 9 to 11 before you put a server on the public web.

## License

MIT. See `LICENSE`.
