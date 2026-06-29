from typing import Any

from langchain.messages import RemoveMessage
from langgraph.graph.message import REMOVE_ALL_MESSAGES
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent, AgentState
from langchain.agents.middleware import before_agent, before_model
from langgraph.runtime import Runtime
from langchain_core.runnables import RunnableConfig

@before_model
def trim_messages(state: AgentState, runtime: Runtime) -> dict[str, Any] | None:
    """keep only last few messages to fit context window"""
    messages = state.get("messages", [])
    if len(messages) <= 3:
        return None
    
    first_msg = messages[0]
    # Keep the first message and the last 2 messages
    recent_messages = messages[-3:] if len(messages) % 2 == 0 else messages[-4:]
    new_messages = [first_msg] + recent_messages
    
    return {
        "messages": [
            RemoveMessage(REMOVE_ALL_MESSAGES),
            *new_messages
        ]
    }
    
agent = create_agent(
    # name="trimming_agent",
    model="gpt-4.1-mini",
    system_prompt="You are a helpful assistant",
    middleware=[trim_messages],
    checkpointer=InMemorySaver()
    )

config: RunnableConfig = {"configurable": {"thread_id": "1"}}

agent.invoke({"messages": "hi, my name is Ahtisham"}, config)
agent.invoke({"messages": "i am from pakistan"}, config)
agent.invoke({"messages": "what is the weather like?"}, config)
final_response = agent.invoke({"messages": "what is my name?"}, config)

final_response['messages'][-1].pretty_print()