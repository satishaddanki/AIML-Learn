def determine_route(question: str) -> str:
    """
    Decide which node should handle the user's question.
    """

    question = question.lower()

    if any(word in question for word in [
        "calculate", 
        "math", 
        "compute", 
        "evaluate", 
        "+",
        "-",
        "*",
        "/"]):
        
        return "calculator"
    
    if "time" in question:
        return "time"

    if "read file" in question:
        return "file"

    return "chatbot"