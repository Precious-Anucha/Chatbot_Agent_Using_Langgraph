from __future__ import annotations

from typing import Any, Annotated, Dict, List, TypedDict

from langchain_openai import AzureChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph.message import add_messages
from langgraph.graph.state import END, START, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from .config import AzureOpenAIConfig
from .tools import build_tools


class ChatAgentState(TypedDict):
    """Typed state for the chat agent used by LangGraph."""

    messages: Annotated[List[Dict[str, Any]], add_messages]


def create_llm(config: AzureOpenAIConfig) -> AzureChatOpenAI:
    """Create and configure the Azure OpenAI chat model."""

    return AzureChatOpenAI(
        azure_deployment=config.deployment,
        azure_endpoint=config.endpoint,
        api_version=config.api_version,
        api_key=config.api_key,
        temperature=config.temperature,
    )


def build_graph(config: AzureOpenAIConfig) -> Any:
    """Build and compile the LangGraph for the chat agent."""

    tools = build_tools()
    llm = create_llm(config)
    llm_with_tools = llm.bind_tools(tools)

    graph_builder = StateGraph(ChatAgentState)

    def chatbot(agent: ChatAgentState) -> Dict[str, Any]:
        """Core chatbot node that calls the LLM with tools."""

        return {"messages": llm_with_tools.invoke(agent["messages"])}

    tool_node = ToolNode(tools=tools)

    graph_builder.add_node("chatbot", chatbot)
    graph_builder.add_node("tools", tool_node)

    graph_builder.add_conditional_edges("chatbot", tools_condition)
    graph_builder.add_edge("tools", "chatbot")
    graph_builder.add_edge(START, "chatbot")
    graph_builder.add_edge("chatbot", END)

    memory = MemorySaver()
    return graph_builder.compile(checkpointer=memory)
