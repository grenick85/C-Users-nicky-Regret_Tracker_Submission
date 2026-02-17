import requests
import pathlib
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="EREBUS: Recovery Cortex")

# Use relative paths so it works on ANY drive
BASE_DIR = pathlib.Path(__file__).parent.resolve()
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "MedAIBase/MedGemma1.5:4b"

class RecoverySignal(BaseModel):
    message: str
    heart_rate: int
    voice_pitch: int
    regret_score_b: float

@app.get("/")
async def root():
    return {"status": "Online", "model": MODEL_NAME, "location": str(BASE_DIR)}

@app.post("/chat")
async def trigger_nudge(signal: RecoverySignal):
    prompt = (
        f"DATA: HR={signal.heart_rate}, Regret={signal.regret_score_b}. "
        f"USER: {signal.message}. "
        "As EREBUS, give a 1-sentence clinical advice."
    )
    
    payload = {"model": MODEL_NAME, "prompt": prompt, "stream": False}
    
    try:
        # No timeout for slower CPUs, making it user-friendly for all hardware
        response = requests.post(OLLAMA_URL, json=payload, timeout=None) 
        
        if response.status_code == 200:
            return {"intervention": response.json().get('response')}
        else:
            return {"intervention": f"Status {response.status_code}: Please ensure Ollama is running."}
    except Exception:
        return {"intervention": "Neural Link initializing. Please ensure 'ollama serve' is active and try again."}