from typing import TypedDict, Callable

from langchain.agents import create_agent
from langchain.agents.middleware import (
    wrap_model_call, 
    wrap_tool_call, 
    dynamic_prompt,
    ModelRequest, 
    ModelResponse)
from langchain.messages import ToolMessage

class UserContext(TypedDict):
    user_role: str
    

@dynamic_prompt
def dynamic_system_prompt(request: ModelRequest) -> str:
    """Generate a dynamic system prompt based on user context."""
    user_role = request.runtime.context.get("user_role", "user")
    if user_role == "admin":
        return "You are an assistant for an admin user. Provide detailed and technical answers."
    else:
        return "You are an assistant for a regular user. Provide clear and concise answers."
    
    
agent = create_agent(
    name = "research_assistant",
    model="gpt-4.1-mini",
    middleware=[dynamic_system_prompt],
    context_schema=UserContext
)
# The system prompt will be set dynamically based on context
result = agent.invoke(
    input = {"messages": [
        {"role": "user", "content": "What is the capital of France?"}
    ]},
    context = {"user_role": "admin"}
)

print(result['messages'][-1].content)