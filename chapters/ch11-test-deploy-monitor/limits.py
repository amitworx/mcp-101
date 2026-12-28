import time
from collections import defaultdict, deque
from collections.abc import Callable


class RateLimit:
    """Allow each caller a number of calls per minute."""

    def __init__(self, per_minute: int, clock: Callable[[], float] = time.monotonic) -> None:
        self.per_minute = per_minute
        self.clock = clock
        self.calls: dict[str, deque[float]] = defaultdict(deque)

    def allow(self, caller: str) -> bool:
        now = self.clock()
        recent = self.calls[caller]
        while recent and now - recent[0] >= 60:
            recent.popleft()
        if len(recent) >= self.per_minute:
            return False
        recent.append(now)
        return True
