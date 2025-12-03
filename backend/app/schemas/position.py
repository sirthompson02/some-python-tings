from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, Field


class PositionBase(BaseModel):
    ticker: str = Field(..., description="Ticker symbol")
    quantity: float = 0.0
    cost_basis: float = 0.0
    purchase_date: Optional[date]


class PositionCreate(PositionBase):
    pass


class PositionRead(PositionBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
