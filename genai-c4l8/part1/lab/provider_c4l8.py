"""The provider seam. Everything the app says to a model goes through one object with the same shape
a real provider has: a request in, a response out, with the tool calls the model asked for and the
usage numbers. Here the provider is local and simulated, so the lesson runs with no account and no
network. Swap this file for a real provider and the rest of the code does not change."""
from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class Usage:
    tokens_in: int
    tokens_out: int


@dataclass
class ToolCall:
    name: str
    arguments: Dict[str, Any]


@dataclass
class Response:
    text: str
    tool_calls: List[ToolCall] = field(default_factory=list)
    usage: Usage = None


def count_tokens(text):
    """A stand-in for the tokenizer: four characters per token, rounded up. The lesson quotes this
    number as an estimate of the same kind a provider reports, not as a real tokenizer."""
    return max(1, (len(text) + 3) // 4)


class LocalProvider:
    name = "local-sim"
    model = "sim-1"

    def complete(self, system, messages, tools=None):
        """Takes the same three things a real provider takes: the system prompt, the message list and
        the tool schemas. Returns text, the tool calls it wants, and usage."""
        from router_c4l8 import propose
        last = messages[-1]["content"]
        call = propose(last, tools or [])
        text = "" if call else "Ask me about an order, a refund, or the store policy."
        tin = count_tokens(system) + sum(count_tokens(m["content"]) for m in messages)
        tout = count_tokens(text) + (count_tokens(str(call.arguments)) if call else 0)
        return Response(text=text, tool_calls=[call] if call else [], usage=Usage(tin, tout))
