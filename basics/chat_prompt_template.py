# from langchain_core.prompts import ChatPromptTemplate
# from langchain_openai import ChatOpenAI

# from dotenv import load_dotenv

# load_dotenv()

# # Step 1: Initialize the model
# llm = ChatOpenAI(
#     model="gpt-4.1-nano",
#     temperature=0.7,       # ↓ = more deterministic, ↑ = creative
# )

# # Define a reusable template
# template = ChatPromptTemplate.from_messages([
#     ("system", "You are a helpful assistant named Ahtisham's Bot."),
#     ("human", "{user_input}"),
# ])

# # Format it with user input
# prompt = template.format(user_input="Explain LangChain in 3 lines.")

# # Optionally inspect the prompt
# print(prompt)

# # Now pass to LLM
# response = llm.invoke(prompt)
# print(response.content)


from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
    "Explain this topic simply: {topic}"
)

formatted_prompt = prompt.invoke({
    "topic": "Machine Learning"
})

print(formatted_prompt)