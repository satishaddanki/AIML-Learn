from app.graph_builder import graph

result = graph.invoke(
    {
        "question": "Can you please list the prerequisites for making a robo hand in Python. And also, what are the necessary components? Please provide a detailed answer."
    }
)
print("FULL RESULT:", result)
print("ANSWER:", result.get("answer"))
print("CATEGORY:", result.get("category"))