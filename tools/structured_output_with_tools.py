from typing_extensions import TypedDict, Callable

from langchain.agents import create_agent
from langchain.messages import ToolMessage
from langchain.tools import tool
from dotenv import load_dotenv
load_dotenv()

    
class WeatherResponse(TypedDict):
    location: str
    
@tool("get_weather_tool", description='Get weather of any city', args_schema=WeatherResponse)
def get_weather(location: str) -> str:
    """Get weather information for a location."""
    print(f"Getting weather for: {location}")
    return f"The weather in {location} is sunny with the temperature of 72 fornheight"


print(f"Name: {get_weather.name}")
print(get_weather.args_schema)
print(get_weather.invoke({"location": "New York"}))



    
agent = create_agent(
    name = "weather_assistant",
    model="gpt-4.1-mini",
    tools=[get_weather],
    response_format=WeatherResponse,
)
# The system prompt will be set dynamically based on context
result = agent.invoke(
    input = {"messages": [
        {"role": "user", "content": "What is the weather in lahore?"}
    ]}
)

print(result['structured_response'])