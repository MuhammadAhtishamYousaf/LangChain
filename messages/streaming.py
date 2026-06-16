from langchain.messages import SystemMessage, HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAI(model="gpt-4.1-mini")

system_msg = SystemMessage("""
You are a senior Python developer with expertise in web frameworks.
""")

messages = [
    system_msg,
    HumanMessage("why people use fastapi while django is more powerfull?", name = "Ahtisham")
]
chunks = []
full_message = None
for chunk in model.stream(messages):
    chunks.append(chunk)
    print(chunk.text)
    full_message = chunk if full_message is None else full_message + chunk

print("Number of chunks:", len(chunks))    
print("Full message:", full_message.text)
