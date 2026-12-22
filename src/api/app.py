"""Run from the project folder: uvicorn src.api.app:app"""

from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from src.screening.triage import DISCLAIMER, QUESTIONS, screen

app = FastAPI(title="MediGuide", description=DISCLAIMER)


class ScreenRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    age: int = Field(ge=0, le=120)
    answers: dict[str, Literal["yes", "no", "not_sure"]] = Field(
        examples=[{"chest_pain": "yes", "sweating": "yes"}]
    )


@app.get("/questions")
def questions():
    return QUESTIONS


@app.post("/screen")
def screen_endpoint(request: ScreenRequest):
    try:
        return screen(request.age, request.answers)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))
