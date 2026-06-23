from langchain.agents import create_agent
from langgraph.config import get_stream_writer
from langchain.messages import HumanMessage, AIMessage, AIMessageChunk, ToolMessage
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
    
    writer = get_stream_writer()

    # Only progress logs (NOT tool output)
    writer(f"🔍 Looking up weather data for {city}...")
    writer(f"📡 Fetching latest meteorological data...")
    writer(f"✅ Data received for {city}")

    return f"It's always sunny in {city}!"


agent = create_agent(
    model="gpt-4.1-nano",
    tools=[get_weather],
)


messages = {
    "messages": [
        HumanMessage(content="What is the weather in Lahore?")
    ]
}


print("User query received...\n")

final_answer_started = False


for stream_type, payload in agent.stream(
    messages,
    stream_mode=["custom", "messages"]
):
    # print(f"Stream Type: {stream_type},  Payload: {payload}")
    
    if stream_type == 'custom':
        print(payload)
    
    if stream_type == 'messages':
        token, metadata = payload
    
        if metadata['langgraph_node'] != 'model':
            continue
        
        if token.content:
            print(token.content)
    # for block in token.content_blocks:
        
    #     if block['type'] == 'text':
    #        continue
       
    #     text = block['text']
        
    #     if text:
    #         print(text, end = '', flush = True)