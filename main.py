import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq
import uvicorn

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

memory = {}

class ChatRequest(BaseModel):
    message: str
    player: str

@app.post("/chat")
async def chat(data: ChatRequest):

    if data.player not in memory:
        memory[data.player] = [
            {
                "role": "system",
                "content": "You are CubeAI, a smart Roblox AI assistant."
            }
        ]

    memory[data.player].append({
        "role": "user",
        "content": data.message
    })

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=memory[data.player],
        temperature=1,
        max_completion_tokens=1024,
        top_p=1,
        stream=False
    )

    reply = completion.choices[0].message.content

    memory[data.player].append({
        "role": "assistant",
        "content": reply
    })

    return {
        "response": reply
    }

@app.get("/")
async def root():
    return {"status": "CubeAI is running"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)