from fastapi import FastAPI
from pydantic import BaseModel
from story_logic import generate_story

app = FastAPI()

class StoryInput(BaseModel):
    session_id: str
    previous_text: str
    user_choice: str

@app.post("/next")
def next_turn(data: StoryInput):
    result = generate_story(data.previous_text, data.user_choice, data.session_id)
    return result
