import os
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

app = FastAPI()

# Initialize the model (Make sure OPENAI_API_KEY is in your environment)
model = ChatOpenAI(model="gpt-4.1-nano", streaming=True)

async def generate_chat_responses(message: str):
    """
    Generator that calls LangChain's astream and yields chunks.
    """
    async for chunk in model.astream([HumanMessage(content=message)]):
        # Extract the text content from the chunk
        
        content = chunk.content
        if content:
            yield content

@app.get("/chat-stream")
async def chat_stream(message: str):
    return StreamingResponse(
        generate_chat_responses(message), 
        media_type="text/event-stream"
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)