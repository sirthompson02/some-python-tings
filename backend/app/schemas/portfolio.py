from datetime import date, datetime
from typing import List, Optional

from pydantic import BaseModel, Field

from app.schemas.position import PositionCreate, PositionRead


class PortfolioBase(BaseModel):
    name: str
    risk_free_rate: Optional[float] = Field(None, description="Override risk-free rate per portfolio")


class PortfolioCreate(PortfolioBase):
    positions: List[PositionCreate] = []


class PortfolioRead(PortfolioBase):
    id: int
    created_at: datetime
    positions: List[PositionRead] = []

    class Config:
        orm_mode = True
