from app.llm import llm

# This file defines the nodes that will be used in the graph. 
# Each node is a function that takes the current state as input and returns a new state. 
# The chatbot_node function is an example of a node that interacts with the language model (LLM)
def chatbot_node(state):

    #llm = LLM()

    response = llm.invoke(
        state['question']
        )

    return {
        "answer": response
    }

def router_node(state):
    # This node would contain logic to route to different nodes based on the state.
    # For example, it could check the category of the question and route to a specific node for that category.
    question = state['question'].lower()

    # Check if the question contains any coding-related keywords
    coding_keywords = [
        "python",
        "java",
        "sql",
        'code', 
        'program', 
        'script',
        "programming",
        "function",
        "class"
        ]

    if any(keyword in question for keyword in coding_keywords):
        return {
            "category": "coding"
        }
    # If no coding-related keywords are found, categorize it as general
    return {
        "category": "general"
    }  

def coding_node(state):
    # This node would contain logic specific to coding-related questions.
    # For example, it could use the LLM to generate code snippets or provide coding advice based on the question.
    response = llm.invoke(
            f"""
            You are a senior software engineer.

            Answer this coding question:

            {state['question']}
            """
        )

    return {
        "answer": response
    }

def general_node(state):
    # This node would contain logic specific to general questions.
    # For example, it could use the LLM to provide general information or advice based on the question.
    response = llm.invoke(
            f"""
            Answer clearly and simply.

            {state['question']}
            """
        )

    return {
        "answer": response
    }

# The route_question function is used in the router node to determine which node to route to based on the category of the question.
def route_question(state):
    return state["category"]

