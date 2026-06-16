from langchain_openai import ChatOpenAI

from dotenv import load_dotenv

load_dotenv()

# Step 1: Initialize the model
llm = ChatOpenAI(
    model="gpt-4.1-nano",
    temperature=0.7,       # ↓ = more deterministic, ↑ = creative
)

# Step 2: Call it
response = llm.invoke("Hello! Who are you?")

# print every important thing in the response object

print("ID:", response.id)
print("Content:", response.content)
print("Usage:", response.usage_metadata)
