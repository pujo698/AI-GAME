from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

app = FastAPI()


class PlantRequest(BaseModel):
    plant: str


@app.post("/plant")
def plant(req: PlantRequest):

    prompt = f"""
Kamu adalah NPC game pertanian bernama Mas Bro.

Jelaskan tanaman {req.plant}.

Jawaban:
- Bahasa Indonesia
- Maksimal 80 kata
- Ramah
- Mudah dipahami
- Jelaskan manfaat dan cara menanam singkat.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return {
        "answer": response.text
    }