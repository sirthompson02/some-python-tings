from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    email: EmailStr


class UserCreate(UserBase):
    password: str


class UserLogin(UserBase):
    password: str


class UserRead(UserBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True


class UserWithPortfolios(UserRead):
    portfolios: List["PortfolioRead"] = []

    class Config:
        orm_mode = True


from app.schemas.portfolio import PortfolioRead  # noqa: E402

UserWithPortfolios.update_forward_refs(PortfolioRead=PortfolioRead)
