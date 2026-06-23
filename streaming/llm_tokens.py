from langchain.agents import create_agent

from dotenv import load_dotenv
load_dotenv()

def get_weather(city: str) -> str:
    """
    Get the current weather for a given city.

    Args:
        city: City name.

    Returns:
        Weather description.
    """
    return f"It's always sunny in {city}!"

agent = create_agent(
    model="gpt-4.1-nano",
    tools=[get_weather],
)

messages = {"messages" : [{"role": "user", "content": "what is the weather in lahore?"}]}

for chunk in agent.stream(messages, stream_mode="messages", version="v2"):
    if chunk["type"] != "messages":
        continue

    token, metadata = chunk["data"]
    
    if metadata['langgraph_node'] != 'model':
        continue

    print(token.content, end = '', flush=True)