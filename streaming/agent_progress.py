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

input_state = {"messages" : [{"role": "user", "content": "what is the weather in lahore?"}]}

for chunk in agent.stream(
    input_state,
    stream_mode="updates",
    version="v2"
):
    for step, data in chunk["data"].items():

        message = data["messages"][-1]

        print("\n" + "=" * 60)
        print("NODE:", step)
        print("MESSAGE TYPE:", type(message).__name__)
        print("CONTENT:", message.content)

        if hasattr(message, "tool_calls") and message.tool_calls is not None:
            for tool in message.tool_calls:
                print(tool['name'])
                print(tool['args'])

        # if hasattr(message, "usage_metadata"):
        #     print("TOKENS:", message.usage_metadata)

        # if hasattr(message, "response_metadata"):
        #     print(
        #         "FINISH REASON:",
        #         message.response_metadata.get("finish_reason")
        #     )