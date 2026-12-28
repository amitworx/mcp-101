# Chapter 14: exercise answers

1. **What kind of tool?** (a) A normal tool. It takes a moment. (b) A pair of tools, one to start and one to check, or a Task when your SDK and your clients support it. (c) Something else: make the report on a schedule, and let a normal tool or a resource return the finished copy.
2. **Check a `server.json`.** See `exercise_2.py`.
3. **A second tool.** Add this to `src/chai_tea_guide/__init__.py`:

   ```python
   @mcp.tool()
   def list_teas() -> list[str]:
       """List the teas in the guide."""
       return list(GUIDE)
   ```

   The version changes in `pyproject.toml`, in `server.json` (twice: for the server and for the package), and in `MCPServer(...)`. A new tool that doesn't break anything is usually a minor version, so 0.2.0.
