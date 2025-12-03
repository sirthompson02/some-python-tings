from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    sub: EmailStr
    exp: Optional[int] = None
    iat: Optional[int] = None
    owner_id: Optional[int] = None


class Message(BaseModel):
    message: str


class HealthStatus(BaseModel):
    status: str
    version: str
    timestamp: datetime
