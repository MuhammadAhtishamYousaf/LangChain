from langchain.agents import create_agent, AgentState
from langchain.tools import tool, ToolRuntime
from langgraph.checkpoint.memory import InMemorySaver


class CustomAgentState(AgentState):
    user_id: str
    preferences: dict

@tool("get_weather_tool", description='Get weather of any city')
def get_weather(location: str) -> str:
    """Get weather information for a location."""
    print(f"Getting weather for: {location}")
    return f"The weather in {location} is sunny with the temperature of 72 fornheight"

agent = create_agent(
    "gpt-4.1-mini",
    tools=[get_weather],
    state_schema=CustomAgentState,
    checkpointer=InMemorySaver(),
)

# Custom state can be passed in invoke
result = agent.invoke(
    {
        "messages": [{"role": "user", "content": "Hello"}],
        "user_id": "user_123",
        "preferences": {"theme": "dark"}
    },
    {"configurable": {"thread_id": "1"}})

print(result['messages'][-1].content)