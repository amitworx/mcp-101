# Chapter 13: exercise answers

1. **Which abilities for whom?** One sensible answer:
   - Reading products: fine for both.
   - Creating a refund: not for the support assistant as it stands. If the team needs it, build a narrow tool with a highest amount and an approval that shows the order and the sum. On a test site, a developer can have it.
   - Changing settings: for nobody on a live shop. On a test site, a developer can have it.
2. **`orders-today`.** See `exercise_2.php`. It returns counts and no names.
3. **An email tool.** One possible design:
   - Input: the order number, and the text of the message. No address. The shop looks up the customer's address itself, so a fooled model can't send the message somewhere else.
   - Limits: plain text only, a longest length, and one email per order per hour.
   - Before approval, the person sees the customer's name, the order number and the *whole* text, exactly as it will be sent.
   - It gets a capability of its own, such as `chai_email_customers`, and every message is saved as a note on the order.
