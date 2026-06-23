from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, AIMessage, SystemMessage

from dotenv import load_dotenv
load_dotenv()

model = init_chat_model("gpt-4.1-mini")

system_msg = SystemMessage("You are a helpful assistant.")
human_msg = HumanMessage("Hello, how are you?")

# Use with chat models
messages = [system_msg, human_msg]
response: AIMessage = model.invoke(messages)  # Returns AIMessage

# print content and metadata
print("Content:", response.content)
print("Metadata:", response.usage_metadata)