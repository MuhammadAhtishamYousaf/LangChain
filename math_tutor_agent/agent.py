from typing import Any, Literal
from pydantic import BaseModel

from langchain.agents import create_agent
from langchain.tools import tool
from langchain.agents import AgentState


@tool
def math_solver_tool(a: str, b: str, operator: Literal["+", "-", "*", "/"]) -> str:
    """
    A tool that solves math problems.
    Parameters:
    - a: The first number as a string.
    - b: The second number as a string.
    - operator: The mathematical operator to use.
    """
    # Convert the string numbers to floats
    num_a = float(a)
    num_b = float(b)

    # Perform the operation
    if operator == "+":
        result = num_a + num_b
    elif operator == "-":
        result = num_a - num_b
    elif operator == "*":
        result = num_a * num_b
    elif operator == "/":
        result = num_a / num_b

    # Return the result as a string
    return str(result)

class CustomAgentState(AgentState):
    user_level = "beginner"  # Example of a custom state variable to track the user's math proficiency level

class MathResponse(BaseModel):
    result: str
    
    
tutor_agent = create_agent(
    name="math_tutor_agent",
    system_prompt="A helpful math tutor agent that can assist with various math problems like addition, subtraction, multiplication, and division.",
    tools=[math_solver_tool],
    state_schema=CustomAgentState,
    response_schema=MathResponse,
    # response_format=
    
)

tutor_agent.invoke("What is 5 + 3?")