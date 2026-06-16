from langchain.agents import create_agent


def get_weather(city: str) -> str:
    """Get weather for a given city."""

    return f"It's always sunny in {city}!"

agent = create_agent(
    model="gpt-4.1-nano",
    tools=[get_weather],
)

messages = {"messages" : [{"role": "user", "content": "what is the weather in lahore?"}]}
for chunk in agent.stream(messages, stream_mode="messages", version="v2"):
    # print(f"✅ Chunk: {chunk}")
    if chunk['type'] == 'messages':
        token, metadata  = chunk['data']
        # print(f"Node : {metadata['langgraph_node']}")
        print()
        print(f"Token: {token.content}", end = " ", flush=True)
