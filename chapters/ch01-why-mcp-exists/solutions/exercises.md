# Chapter 1: exercise answers

1. **Count the connections.** Without a standard, 4 × 5 = 20 custom connections. With one, 4 + 5 = 9 pieces.
2. **Tool, resource or prompt?** Other answers can be right if you can defend them.
   - Cancel an order: tool. It does something.
   - The shop's returns policy: resource. It is there to be read.
   - A ready-made "summarise this week's complaints" request: prompt.
   - Send a delivery update by email: tool.
   - The list of teas with their ingredients: resource.
   - A template for writing a polite refund reply: prompt.
3. **A third assistant.** See `exercise_3.py`. All the new code is wrapping. `order_status` didn't change.
4. **MCP or not?**
   - A nightly stock report by email: no. No AI is involved, and a scheduled script does the job.
   - A booking service whose customers use several AI apps: yes. One server can serve them all.
   - One in-house chatbot with one simple lookup: probably not yet. Plain function calling is enough until a second app needs the lookup.
5. **Explain it to a client.** One possible answer: "AI assistants can't see your shop's information on their own. MCP is a standard way to plug your shop into them, so we build that connection once instead of once per assistant. You still decide what each assistant is allowed to see and do."
