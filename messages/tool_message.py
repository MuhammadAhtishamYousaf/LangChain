from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain_core.messages import ToolMessage
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAI(model="gpt-4.1-mini")

@tool
def get_weather(location: str) -> str:
    """Get the current weather for a location"""
    return f"The weather in {location} is 72 degrees and sunny."

tools = [get_weather]
tool_map = {t.name: t for t in tools}

model_with_tools = model.bind_tools(tools)

messages = [("human", "What is the weather in London?")]

# Step 1: model decides to call a tool
response = model_with_tools.invoke(messages)
messages.append(response)

# Step 2: execute the tool(s) and append results
for tool_call in response.tool_calls:
    result = tool_map[tool_call["name"]].invoke(tool_call["args"])
    messages.append(ToolMessage(content=result, tool_call_id=tool_call["id"]))

# Step 3: model generates final answer using tool results
final_response = model_with_tools.invoke(messages)
print(final_response.content)
