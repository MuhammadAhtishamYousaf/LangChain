from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Create prompt template
prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in simple words"
)

# Create model
model = ChatOpenAI(
    model="gpt-4o-mini"
)

# Create parser
parser = StrOutputParser()

# Create chain
chain = prompt | model | parser

# Execute chain
response = chain.invoke({
    "topic": "Deep Learning"
})

print(response)