
# This is the main entry point for the application. It initializes the necessary components and runs the main loop.
# this is for langchain.
# from app.chains import chain

# response = chain.invoke(
#     {
#         "question": "Explain Python generators"
#     }
# )

# print(response)

# this is for langgraph.
from app.graph_builder import graph

result = graph.invoke(
    {
        "question": "What are the three formulas for motion in physics?"
    }
)

print(result)