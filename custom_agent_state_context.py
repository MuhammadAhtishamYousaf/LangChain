from typing import Optional

from langchain.agents import create_agent, AgentState
from langchain.tools import tool, ToolRuntime
from langgraph.checkpoint.memory import InMemorySaver
from pydantic import BaseModel
from langgraph.types import Command
from langchain.messages import ToolMessage
from langchain.agents.middleware import before_model, dynamic_prompt, ModelRequest, ModelResponse
from dotenv import load_dotenv

load_dotenv()

class CustomAgentState(AgentState):
    # user_name: Optional[str]
    user_name: str | None

class CustomContext(BaseModel):
    user_id: str
    user_name: str
    
@tool
def update_user_info(runtime: ToolRuntime) -> Command:
    """look up and update user info"""
    print(f"Calling Update user info")
    user_id = runtime.context.user_id
    name = "Ahtisham" if user_id == "user_123" else "Unknown user"

    command = Command(update={
        "user_name": name,
        # update the message history
        "messages":[ToolMessage(
            tool_call_id=runtime.tool_call_id,
            content=f"User name updated to {name}"
        )]
    })
    
    return command

@tool 
def greet(runtime: ToolRuntime) -> str | Command:
    """Greet the user by name if available"""
    print(f"Calling greet tool")
    user_name = getattr(runtime.state, 'user_name', None)
    
    if user_name is None:
        return Command(update={
            "messages": [ToolMessage(
                tool_call_id=runtime.tool_call_id,
                content="User name not found, asking user for name"
            )]
        })
            
    
    return f"Hello, {user_name}! How can I assist you today?"
    
@dynamic_prompt
def dynamic_system_prompt(request: ModelRequest):
    """Generate a dynamic system prompt based on user context."""
    user_name = getattr(request.runtime.state, 'user_name', 'User')
    system_prompt = f"You are a helpful assistant. Address the user as {user_name}."
    return system_prompt


agent = create_agent(
    model = "gpt-4.1-nano",
    state_schema=CustomAgentState,
    context_schema=CustomContext,
    middleware=[dynamic_system_prompt],
    tools=[update_user_info, greet],
    checkpointer=InMemorySaver(),
)

# Custom state can be passed in invoke
result = agent.invoke(
    {"messages": [{"role": "user", "content": "greet the user"}]},
    context=CustomContext(user_id = "user_123", user_name="Ahtisham"),
    config={"configurable": {"thread_id": "2"}}
)
print(result['messages'][-1].content)