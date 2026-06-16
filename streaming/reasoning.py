from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.runnables import Runnable
from langchain.messages import AIMessageChunk
from dotenv import load_dotenv

load_dotenv()


model = ChatOpenAI(
    model="gpt-4o-mini",
    timeout=None
)

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

agent: Runnable = create_agent(
    model = model,
    tools=[get_weather],
)

messages = {"messages" : [{"role": "user", "content": "what is the weather in lahore?"}]}
for token , metadata in agent.stream(messages, stream_mode="messages"):
    if not isinstance(token, AIMessageChunk):
        continue
    
    reasoning = [r for r in token.content_blocks if r['type'] == 'reasoning']
    text = [t for t in token.content_blocks if t['type'] == 'text']

    if reasoning:
        print(f"🧠 Reasoning: {reasoning[0]['reasoning']}", end = "")
    
    if text:
        print(f"💬 Text: {text[0]['text']}", end = "")

    