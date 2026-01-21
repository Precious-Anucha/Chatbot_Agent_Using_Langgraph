from __future__ import annotations

from typing import List

from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper


def build_tools(k: int = 1) -> List[WikipediaQueryRun]:
    """Create the set of external tools available to the agent."""

    api_wrapper = WikipediaAPIWrapper(k=k)
    wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)
    return [wiki_tool]
