# Chapter 5: exercise answers

1. **Better descriptions.** Yours will differ. Look for "what" and "when".
   - `update_customer_address`: "Change the delivery address of one customer. Use when a customer says they have moved. Orders that have already left keep the old address."
   - `weekly_sales_report`: "Total sales and the five best-selling teas for one week. Use for questions about how a week went."
   - `email_customer`: "Send one email to one customer straight away. Use only after a person has approved the text. It can't be unsent."

   The names changed too. `update`, `rpt` and `send` don't say what they work on.
2. **A highest price.** See `exercise_2.py`. `Field(gt=0)` refuses a price below zero.
3. **Five tools into two.**
   - `find_customer(email=None, phone=None, customer_id=None)`. Raise a `ToolError` that asks for one of the three if all are empty.
   - `list_orders(customer_id, only_open=False, limit=10)`.
