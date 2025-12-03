from typing import Generator

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import get_db
from app.models.user import User
from app.schemas.auth import TokenPayload
from app.utils.security import decode_token

reusable_oauth2 = OAuth2PasswordBearer(tokenUrl="/api/auth/login")
settings = get_settings()


def get_db_session() -> Generator:
    yield from get_db()


def get_current_user(db: Session = Depends(get_db_session), token: str = Depends(reusable_oauth2)) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload: TokenPayload = decode_token(token)
    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(User.email == payload.sub).first()
    if user is None:
        raise credentials_exception
    return user
