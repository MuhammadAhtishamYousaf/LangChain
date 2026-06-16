from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain.agents.middleware import (
    wrap_model_call, 
    wrap_tool_call,
    ModelRequest, 
    ModelResponse)
from langchain.tools import tool
from langchain.messages import ToolMessage
from dotenv import load_dotenv
from typing import Callable
load_dotenv()

basic_model = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0.1,
    max_tokens=1000,
    timeout=30
    # ... (other params)
)

advanced_model = ChatOpenAI(
    model="gpt-4.1",
    temperature=0.1,
    max_tokens=1000,
)


@tool
def search(query: str) -> str:
    """Search for information."""
    print(f"Performing search for: {query}")
    return f"Results for: {query}"

@tool
def get_weather(location: str) -> str:
    """Get weather information for a location."""
    print(f"Getting weather for: {location}")
    return f"Weather in {location}: Sunny, 72°F"


@wrap_model_call
def dynamic_model_selection(
    request: ModelRequest, 
    handler: Callable[[ModelRequest], ModelResponse]) -> ModelResponse:
    """Middleware to dynamically select the model based on the input."""
    state = request.state
    message_count = len(state.get("messages", []))
    if message_count > 10:
        # Use an advanced model for longer conversations
        model = advanced_model
    else:
        model = basic_model

    return handler(request.override(model=model))

@wrap_tool_call
def handle_tool_errors(
    request: ModelRequest,
    handler: Callable[[ModelRequest], ModelResponse]) -> ModelResponse:
    """Middleware to handle errors from tool calls."""
    try:
        return handler(request)
    except Exception as e:
        
        print(f"Error occurred while calling tool: {e}")
        return ToolMessage(
            content="An error occurred while processing your request.",
            tool_call_id = request.tool_call['tool_call_id'],
            tool_name = request.tool_call['tool_name']
        )

agent = create_agent(
    name="search_and_weather_agent",
    model=basic_model,
    tools=[search, get_weather],
    middleware=[dynamic_model_selection, handle_tool_errors],
    system_prompt="Answer questions abotut various topics, using search and weather tools as needed."
)

result = agent.invoke(
    {"messages": [
        {"role": "user", "content": "What is the weather like in Paris?"}
    ]}
)
print(result['messages'][-1].content)