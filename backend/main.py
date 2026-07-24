from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from agent.interior_agent import generate_design_plan
from agent.prompt_parser import parse_user_prompt

load_dotenv()

import os

print("OPENAI KEY:", os.getenv("OPENAI_API_KEY"))

app = FastAPI(
    title="RoomWise AI Interior Designer Agent"
)

app.add_middleware(
    CORSMiddleware,
   allow_origins=[
    "http://localhost:5173",
    "http://localhost:5175",
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class DesignRequest(BaseModel):
    prompt: str


@app.get("/")
def home():
    return {
        "message": "RoomWise AI Agent is running 🚀"
    }


@app.post("/generate-design")
def generate_design(request: DesignRequest):
    try:
        parsed = parse_user_prompt(request.prompt)
        print(parsed)

        plan = generate_design_plan(
            room_type=parsed["room_type"],
            length_cm=parsed["length_cm"],
            width_cm=parsed["width_cm"],
            budget=parsed["budget"],
            style=parsed["style"],
            must_haves=parsed["must_haves"],
            constraints=parsed["constraints"],
        )

        return plan

    except Exception as e:
        import traceback
        traceback.print_exc()
        raise e