from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
import uuid

from tts_engine import generate_audio

app = FastAPI()

# ✅ CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Ensure folder exists
OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ✅ Serve files at /audio (IMPORTANT)
app.mount("/audio", StaticFiles(directory=OUTPUT_DIR), name="audio")


class RequestModel(BaseModel):
    text: str
    target_word: str
    factor: float


@app.post("/generate")
def generate(request: RequestModel):

    uid = uuid.uuid4().hex

    original_file = f"original_{uid}.wav"
    modified_file = f"modified_{uid}.wav"

    original_path = os.path.join(OUTPUT_DIR, original_file)
    modified_path = os.path.join(OUTPUT_DIR, modified_file)

    # ✅ MUST save files inside this function
    generate_audio(
        text=request.text,
        target_word=request.target_word,
        factor=request.factor,
        original_path=original_path,
        modified_path=modified_path
    )

    # ✅ RETURN CORRECT URL PATHS
    return {
        "original": f"/audio/{original_file}",
        "modified": f"/audio/{modified_file}"
    }