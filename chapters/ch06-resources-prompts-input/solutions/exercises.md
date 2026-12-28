# Chapter 6: exercise answers

1. **One tea by name.** Raise `ResourceNotFoundError` for a tea that doesn't exist, so that the client can tell "no such thing" from a crash.

   ```python
   TEAS = {"sencha": "A fresh, grassy green tea from Japan."}

   @mcp.resource("shop://teas/{name}", mime_type="text/plain")
   def tea(name: str) -> str:
       """A short description of one tea."""
       if name not in TEAS:
           raise ResourceNotFoundError(f"There is no tea called '{name}'.")
       return TEAS[name]
   ```

2. **A refund prompt.** The rule is the valuable part. Yours may be different.

   ```python
   @mcp.prompt(title="Reply about a refund")
   def refund_reply(order_number: str, reason: str) -> str:
       """Draft a reply to a customer who wants a refund."""
       return (
           f"Look up order {order_number}. The customer wants a refund because: {reason}. "
           "Write a kind reply. Don't say that the refund is approved. "
           "Say that a person will decide within one working day."
       )
   ```

3. **Choose a delivery day.** See `exercise_3.py`. Only an accepted form changes the day.
