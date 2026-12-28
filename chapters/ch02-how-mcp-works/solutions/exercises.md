# Chapter 2: exercise answers

1. **Host, client or server?** (a) host, (b) server, (c) client.
2. **The order of events.** The client fetches the list of tools; the person asks a question; the model asks for a tool; the client sends `tools/call`; the server returns a result; the model writes the answer.
3. **Order 9999 by hand.** See `exercise_3.py`. The reply is a result, because MCP did its job. The shop just has no such order.
4. **A restart between two requests.** They're wrong. Each request stands on its own, so the client sends the next one as usual. The only thing at risk is anything that the server kept in its own memory instead of in a database.
