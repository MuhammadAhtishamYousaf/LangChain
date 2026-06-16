from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv

load_dotenv()
llm = ChatOpenAI(model="gpt-4.1-nano", temperature=0.4)

template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{user_input}"),
])

print(template.format(user_input="What is LangChain?"))
# Create a simple chain: prompt → LLM
# chain = template | llm

# # Run the chain
# response = chain.invoke({"user_input": "What is LangChain?"})
# print(response.content)