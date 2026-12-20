from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Jarvis Mobile Bridge")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {"status": "online", "message": "Jarvis Bridge is active."}

@app.post("/chat")
async def chat(request: ChatRequest):
    # This is where the logic happens. 
    # Currently, it will echo back a confirmation for testing.
    user_message = request.message
    
    # Placeholder for AI Logic
    # In the next step, we can connect this to a local model (Ollama) 
    # or an API provider.
    response = f"Senhor, recebi sua mensagem: '{user_message}'. O sistema está operacional."
    
    return {"response": response}

if __name__ == "__main__":
    # Running on port 8000
    uvicorn.run(app, host="0.0.0.0", port=8000)
