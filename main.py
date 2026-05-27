from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(
    title="Gemini Ask API",
    description="API que responde usando Google Gemini",
    version="1.2"
)

class Question(BaseModel):
    question: str

class Answer(BaseModel):
    response: str

# Cliente Gemini
client = genai.Client(api_key=os.getenv("API"))

@app.post("/ask", response_model=Answer)
async def ask_question(q: Question):
    try:
        # Modelo más recomendado actualmente (abril 2026)
        response = client.models.generate_content(
            model="gemini-2.5-flash",   
            contents=q.question
        )
        return {"response": response.text}
    
    except Exception as e:
        return {"response": f"Error: {str(e)}"}

@app.get("/")
async def root():
    return {"message": "API funcionando Ve a /docs"}

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
