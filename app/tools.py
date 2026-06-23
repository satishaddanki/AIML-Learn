from datetime import datetime

def get_current_time():
    """
    Returns the current date and time as a string in the format 'YYYY-MM-DD HH:MM:SS'.
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def calculator(expression: str) -> str:
    """
    Evaluates a mathematical expression and returns the result.
    """
    try:
        result = eval(expression)
        return result
    except Exception as e:
        return f"Error: {e}"