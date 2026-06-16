from langchain.tools import tool, ToolRuntime
from langchain.messages import HumanMessage

from dataclasses import dataclass
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent, AgentState
from langchain.tools import tool, ToolRuntime


USER_DATABASE = {
    "user123": {
        "name": "Alice Johnson",
        "account_type": "Premium",
        "balance": 5000,
        "email": "alice@example.com"
    },
    "user456": {
        "name": "Bob Smith",
        "account_type": "Standard",
        "balance": 1200,
        "email": "bob@example.com"
    }
}

@dataclass
class UserContext:
    user_id: str
    
class CustomState(AgentState):
    preferences: dict
    
@tool
def get_last_tool_messsage(runtime: ToolRuntime):
    """Get the most recent message from the user"""
    messages = runtime.state['messages']

    for message in reversed(messages):
        if isinstance(message, HumanMessage):
            return message.content
    return "No human message found"


@tool
def get_user_preferences(runtime: ToolRuntime):
    """Get user preferences from the state"""
    print(f"Getting preferences")
    preferences = runtime.state.get('preferences', {})
    return preferences
@tool
def get_account_info(runtime: ToolRuntime[UserContext]):
    """Get account information for the user"""
    user_id = runtime.context.user_id
    if user_id in USER_DATABASE:
        user_data = USER_DATABASE.get(user_id)
        return f"Account holder: {user_data['name']}\nType: {user_data['account_type']}\nBalance: ${user_data['balance']}"
    if not user_data:
        return f"No account found for user ID: {user_id}"

financial_agent = create_agent(
    name = "financial_assistant",
    model="gpt-4.1-mini",
    tools=[get_account_info, get_last_tool_messsage, get_user_preferences],
    system_prompt="You are a financial assistant",
    state_schema=CustomState
)

result = financial_agent.invoke({ 
        "messages": [{"role": "user", "content": "What are my preferences?"}],
        "preferences": {"theme": "dark", "notifications": "enabled"}
    },
    context=UserContext(user_id="user123")
)

print(result['messages'][-1].content)
