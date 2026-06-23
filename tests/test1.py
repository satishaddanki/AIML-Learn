from app.graph_builder import graph

result = graph.invoke({
    "question": "Who are you?"
})

print("FULL RESULT:", result)
print("ANSWER:", result.get("answer"))
#print("CATEGORY:", result.get("category"))
print("NEXT NODE:", result.get("next_node"))