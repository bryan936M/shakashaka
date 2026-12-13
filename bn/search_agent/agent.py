# imports
from langgraph.graph import END, START, StateGraph

from search_agent.utils.state import MessageState


# Setup a node func
def generate_web_query(state: MessageState) -> MessageState:
    """3 keyword searches for live, messy web articles"""
    return {
        "query": "What is PDF format?",
        "client": {
            "first_name": "Bryan", 
            "last_name": "Murasira", 
            "location": None
        },
    }


# Declare a graph object
graph_builder = StateGraph(MessageState)

# Give graph nodes and edges
graph_builder.add_node(generate_web_query)

graph_builder.add_edge(START, "generate_web_query")
graph_builder.add_edge("generate_web_query", END)

# compile the graph
graph = graph_builder.compile()
