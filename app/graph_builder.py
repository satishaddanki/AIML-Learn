from langgraph.graph import StateGraph

from app.graph_state import AgentState
from app.graph_nodes import chatbot_node
from app.nodes.router_node import router_node

builder = StateGraph(AgentState)

builder.add_node("router", router_node)
builder.add_node("chatbot", chatbot_node)

builder.set_entry_point("router")
builder.add_conditional_edges(
    "router",
    lambda state: state["next_node"],
    {
        "chatbot": "chatbot"
    }
)

builder.set_finish_point("chatbot")

graph = builder.compile()

# from app.graph_nodes import (
#     #chatbot_node,
#     router_node,
#     coding_node,
#     general_node,
#     route_question
# )

# # This file defines the graph structure for the application. 
# # It uses the StateGraph class to create a graph with nodes and edges that represent the flow of the application. 
# # Each node corresponds to a specific function or action, and the edges define how the state transitions from one node to another. 
# # The graph is then compiled and can be invoked with an initial state to execute the defined flow.
# builder = StateGraph(AgentState)
# #builder.add_node("chatbot", chatbot_node)
# # The router node will determine which node to route to based on the category of the question.
# builder.add_node("router", router_node)
# # The coding node will handle coding-related questions, while the general node will handle general questions.
# builder.add_node("coding", coding_node)
# builder.add_node("general", general_node)

# # Define the edges between the nodes. 
# # The router node will route to either the coding node or the general node based on the category of the question.
# builder.set_entry_point("router")
# # Finish point is not needed in this case since the router node will route to the appropriate node based on the category of the question.
# #builder.set_finish_point("router")

# # Define the conditional edges for the router node.
# builder.add_conditional_edges(
#     "router",
#     route_question,
#     {
#         "coding": "coding",
#         "general": "general"
#     }
# )

# builder.set_finish_point("coding")
# builder.set_finish_point("general")

# graph = builder.compile()