from __future__ import annotations

from typing import Dict, Iterable, List, Any

from .config import AzureOpenAIConfig
from .graph import build_graph


# Initialize shared graph at import time for reuse across calls.
_config = AzureOpenAIConfig.from_env()
_graph = build_graph(_config)


def stream_answer(user_input: str) -> Iterable[List[Dict[str, Any]]]:
    """Yield message lists from the agent as they stream in."""

    config = {"configurable": {"thread_id": "single_session"}}
    events = _graph.stream(
        {"messages": [{"role": "user", "content": user_input}]}, config
    )

    for event in events:
        for value in event.values():
            if "messages" in value and value["messages"]:
                yield value["messages"]


def get_answer(user_input: str) -> List[Dict[str, Any]]:
    """Return the latest message list for a given user input."""

    latest: List[Dict[str, Any]] = []
    for messages in stream_answer(user_input):
        latest = messages
    return latest
