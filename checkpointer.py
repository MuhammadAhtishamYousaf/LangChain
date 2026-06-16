import os
from langchain.agents import create_agent
from langchain.tools import tool
# from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.postgres import PostgresSaver
from dotenv import load_dotenv
load_dotenv()

    
@tool("get_weather_tool", description='Get weather of any city')
def get_weather(location: str) -> str:
    """Get weather information for a location."""
    print(f"Getting weather for: {location}")
    return f"The weather in {location} is sunny with the temperature of 72 fornheight"

DATABASE_URL = "postgresql://postgres:xeven@localhost:5500/postgres?sslmode=disable"

with PostgresSaver.from_conn_string(DATABASE_URL) as checkpointer:
    checkpointer.setup()
    agent = create_agent(
        name = "weather_assistant",
        model="gpt-4.1-mini",
        tools=[get_weather],
        # checkpointer=InMemorySaver()
        checkpointer=checkpointer
    )
    # The system prompt will be set dynamically based on context
    result = agent.invoke(
        input = {"messages": [
            {"role": "user", "content": "Hi my name is Ahtisham, briefly introduce yourself"}
        ]},
        config={"configurable": {'thread_id': 1}}
    )

    print(result.get('messages')[-1].content)