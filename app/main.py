from __future__ import annotations

from typing import Iterable, Dict, Any, List

from .service import get_answer, stream_answer


def print_streamed_answer(user_input: str) -> None:
    """Print streamed responses for a user input."""

    for messages in stream_answer(user_input):
        print("Agent:", messages)


def print_final_answer(user_input: str) -> None:
    """Print only the final response for a user input."""

    final_messages = get_answer(user_input)
    print("Agent (final):", final_messages)


def main() -> None:
    """Basic manual test of the chat agent."""

    questions = [
        "Who won the 2025 Afcon?",
        "What country was it played in?",
        "Where was the final played?",
        "How many country teams participated?",
    ]

    for question in questions:
        print(f"User: {question}")
        print_streamed_answer(question)


if __name__ == "__main__":
    main()