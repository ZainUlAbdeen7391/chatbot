from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage
)

load_dotenv()

app = FastAPI(title="LangChain Chat API")

model = ChatOpenAI()

chat_history = [
    SystemMessage(content="You are a helpful AI assistant.")
]

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str


@app.get("/")
def health_check():
    return {"status": "API is running"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    chat_history.append(HumanMessage(content=request.message))
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    return ChatResponse(response=result.content)



