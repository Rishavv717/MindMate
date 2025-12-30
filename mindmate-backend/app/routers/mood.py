from fastapi import APIRouter

router = APIRouter()

@router.post("/")
def log_mood(mood: str, score: int):
    return {"status": "saved"}