from langchain_core.tools import tool

@tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers and return the result."""
    return a * b

# You can now call it directly
result = multiply.invoke({"a": 5.0, "b": 3.0})
print(result)  # 15.0