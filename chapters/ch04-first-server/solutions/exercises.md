# Chapter 4: exercise answers

1. **Three ways to write 1042.** `"#1042"` and `" 1042 "` both work, because `find_status` removes spaces and a leading `#`. The number `1042` without quotes is refused before the function runs: the type hint says `str`, so the input doesn't fit the schema. (The reply repeats the number as it was typed. Clean it in the server too if you'd like tidier answers.)
2. **`delivery_days`.** See `exercise_2.py`.
3. **Tests for `delivery_days`.** The checks inside `exercise_2.py` are the two tests: one city that works, and one that doesn't. In your own project, turn each into a `test_...` function, like the ones in `test_server.py`. If you change the error message so that it no longer lists the cities, the last check fails.
