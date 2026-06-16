from langchain.agents import create_agent
from langgraph.config import get_stream_writer

def get_weather(city: str) -> str:
    """Get weather for a given city."""

    writer = get_stream_writer()
    # stream any arbitrary data
    writer(f"Looking up data for city: {city}")
    writer(f"Acquired data for city: {city}")
    return f"It's always sunny in {city}!"

agent = create_agent(
    model="gpt-4.1-nano",
    tools=[get_weather],
)

messages = {"messages" : [{"role": "user", "content": "what is the weather in lahore?"}]}
for chunk in agent.stream(messages, stream_mode=["updates", "custom"], version="v2"):
    # Debugging: Print the structure of chunk
    print(chunk)

    # Safely access the data
    if isinstance(chunk['data'], dict):
        print(chunk['data']['model']['messages'][0]['content'])
    else:
        print(chunk['data'])  # Handle string data