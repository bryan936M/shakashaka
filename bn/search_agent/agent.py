# imports
from typing import TypedDict

from langgraph.graph import END, START, StateGraph


# Declare a messagestate object
class MessageState(TypedDict):
    message: str


# Setup a node func
def generate_web_query(state: MessageState) -> MessageState:
    """3 keyword searches for live, messy web articles"""
    return MessageState(message="Bryan Murasira, Software Engineer, Evolve Ltd.")


# Declare a graph object
graph_builder = StateGraph(MessageState)

# Give graph nodes and edges
graph_builder.add_node(generate_web_query)

graph_builder.add_edge(START, "generate_web_query")
graph_builder.add_edge("generate_web_query", END)

# compile the graph
graph = graph_builder.compile()
