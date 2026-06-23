from app.router import determine_route

def router_node(state):
    """
    This node routes the user's question to the appropriate node based on its content.
    """
    question = state["question"]

    route = determine_route(question)

    return {
        "next_node": route
    }

    # question = state.get("question", "")
    # route = determine_route(question)

    # if route == "calculator":
    #     return {
    #         "next_node": "calculator_node",
    #         "state": state
    #     }
    # elif route == "time":
    #     return {
    #         "next_node": "time_node",
    #         "state": state
    #     }
    # elif route == "file":
    #     return {
    #         "next_node": "file_node",
    #         "state": state
    #     }
    # else:
    #     return {
    #         "next_node": "chatbot_node",
    #         "state": state
    #     }