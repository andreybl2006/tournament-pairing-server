from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
from .pairings import generate_round_robin

app = FastAPI(title="Tournament Pairing Server")

class ParticipantsRequest(BaseModel):
    participants: List[str] = Field(
        ..., 
        min_length=2,
        description="Список участников турнира",
        examples=[["Спартак", "Зенит", "Динамо", "ЦСКА", "Локомотив"]] # <--- Добавили эту строку
    )

class RoundPair(BaseModel):
    player1: str | None
    player2: str | None

class RoundResponse(BaseModel):
    round_number: int
    pairs: List[RoundPair]

class PairingResponse(BaseModel):
    total_rounds: int
    rounds: List[RoundResponse]

@app.post(
    "/pairings", 
    response_model=PairingResponse,
    openapi_extra={
        "requestBody": {
            "content": {
                "application/json": {
                    "example": {
                        "participants": ["Спартак", "Зенит", "Динамо", "ЦСКА", "Локомотив"]
                    }
                }
            }
        }
    }
)
def create_pairings(request: ParticipantsRequest):
    if len(request.participants) != len(set(request.participants)):
        raise HTTPException(status_code=400, detail="Duplicate participant names")
    raw_rounds = generate_round_robin(request.participants)
    result = []
    for idx, round_pairs in enumerate(raw_rounds, start=1):
        pairs = [RoundPair(player1=p1, player2=p2) for p1, p2 in round_pairs]
        result.append(RoundResponse(round_number=idx, pairs=pairs))
    return PairingResponse(total_rounds=len(result), rounds=result)