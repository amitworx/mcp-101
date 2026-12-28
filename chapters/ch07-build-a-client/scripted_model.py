"""A pretend model. It follows a script, so the loop can be tested for free."""

from dataclasses import dataclass


@dataclass
class ToolCall:
    name: str
    arguments: dict


class ScriptedModel:
    def __init__(self, script: list[ToolCall | str]) -> None:
        self.script = list(script)

    def reply(self, messages: list[dict], tools: list[dict]) -> ToolCall | str:
        """A real model would read the messages and tools. This one doesn't."""
        return self.script.pop(0)
