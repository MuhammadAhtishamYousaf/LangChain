from typing import Any

from langchain.messages import RemoveMessage
from langgraph.graph.message import REMOVE_ALL_MESSAGES
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent, AgentState
from langchain.agents.middleware import SummarizationMiddleware
from langgraph.runtime import Runtime
from langchain_core.runnables import RunnableConfig


agent = create_agent(
    # name="trimming_agent",
    model="gpt-4.1-nano",
    system_prompt="You are a helpful assistant",
    checkpointer=InMemorySaver(),
    middleware=[
        SummarizationMiddleware(
            model='gpt-4.1-nano',
            trigger=("tokens", 100),
            keep= ("messages", 2)
        )],

    )

config: RunnableConfig = {"configurable": {"thread_id": "2"}}

agent.invoke({"messages": "hi, my name is Ahtisham"}, config)
agent.invoke({"messages": "i am from pakistan"}, config)
agent.invoke({"messages": "what is the weather like?"}, config)
final_response = agent.invoke({"messages": "what is my name?"}, config)

final_response['messages'][-1].pretty_print()