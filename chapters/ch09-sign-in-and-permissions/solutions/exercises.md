# Chapter 9: exercise answers

1. **Which answer?** (a) 401, because an expired token is no longer valid. (b) A tool error, with the same words as for an order that doesn't exist. (c) 403, because the token is real but lacks the scope. (d) 401.
2. **`orders:read_all`.** See `exercise_2.py`. The new scope adds a second way in. The rule for customers doesn't change. Make sure that the sign-in service gives this scope only to the support team.
3. **Borrowing the calendar token.** That token was made for the calendar service, so your server shouldn't accept it, and you'd be holding a key to somebody's whole calendar. Let your server connect to the calendar service itself: the person signs in there and agrees to a small scope, and your server keeps its own token for them.
