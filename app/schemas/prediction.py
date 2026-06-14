from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class HistoryPoint(BaseModel):
    timestamp: datetime
    fill_level: float


class PredictionContext(BaseModel):
    is_weekend: bool
    day_of_week: int
    weather: Optional[str] = None
    hour: int


class BinFillRequest(BaseModel):
    bin_id: str
    history: List[HistoryPoint]
    context: PredictionContext


class PredictedPoint(BaseModel):
    timestamp: datetime
    level: float
    confidence: float


class BinFillResponse(BaseModel):
    predicted_full_at: datetime
    confidence: float
    predicted_levels: List[PredictedPoint]
