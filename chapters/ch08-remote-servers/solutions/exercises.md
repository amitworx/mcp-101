# Chapter 8: exercise answers

1. **The visit counter.** Each worker has its own `count`, so the number jumps about: 5, then 2, then 6. It also goes back to zero at every restart. Keep the number in the database, and add to it in one step (`UPDATE ... SET n = n + 1`), so that two workers can't overwrite each other.
2. **`remove_from_basket`.** See `exercise_2.py`. Calling it twice does no harm: the tea is gone after the first call and still gone after the second. That's useful, because a client may repeat a call when the reply was lost.
3. **Time and scope.** Sensible answers, not the only ones:
   - Delivery cities: a day, public.
   - Today's prices: a minute or so, public, if everybody pays the same price.
   - A customer's own order history: private, and very short or not at all.
   - The tool list on a busy deployment day: a few seconds, public. If different users see different tools, make it private.
