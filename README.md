# 🤖 Mini Chatbot using LangChain & FastAPI

This project is a simple **AI-powered chatbot** built using **LangChain**, **OpenAI**, and **FastAPI**.  
It supports both:
- 🖥️ **Command-line chat**
- 🌐 **REST API-based chat**

The chatbot maintains conversation context using chat history.

---

## 🛠 Tech Stack

- Python 3.9+
- LangChain
- OpenAI (via `langchain-openai`)
- FastAPI
- Pydantic
- python-dotenv
- Uvicorn

---

## 📂 Project Structure

---

## 🔐 Environment Setup

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here

📦 Install Dependencies
pip install -r requirements.txt


Example requirements.txt:

fastapi
uvicorn
langchain
langchain-openai
python-dotenv
pydantic

🖥️ Run Command-Line Chatbot
python cli_chat.py

Example:
You: Hello
AI: Hi! How can I help you today?


Type exit or quit to stop the chat.

🌐 Run FastAPI Chatbot Server
uvicorn main:app --reload


Server will start at:

http://127.0.0.1:8000

🔍 API Endpoints
✅ Health Check
GET /


Response:

{
  "status": "API is running"
}

💬 Chat Endpoint
POST /chat

Request Body:
{
  "message": "Hello"
}

Response:
{
  "response": "Hello! How can I assist you?"
}

🧠 How It Works

Uses ChatOpenAI from LangChain

Maintains conversation history using:

SystemMessage

HumanMessage

AIMessage

Chat history allows contextual responses

Same logic is reused for CLI and API
