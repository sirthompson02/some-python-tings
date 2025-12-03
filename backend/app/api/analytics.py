from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api import deps
from app.core.config import get_settings
from app.models.portfolio import Portfolio
from app.schemas.auth import Message
from app.services.metrics import efficient_frontier, fetch_price_history, portfolio_statistics

router = APIRouter(prefix="/analytics", tags=["analytics"])
settings = get_settings()


def _get_portfolio(db: Session, portfolio_id: int, owner_id: int) -> Portfolio:
    portfolio = db.query(Portfolio).filter(Portfolio.id == portfolio_id, Portfolio.owner_id == owner_id).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    return portfolio


@router.get("/{portfolio_id}/metrics")
def compute_metrics(portfolio_id: int, db: Session = Depends(deps.get_db_session), current_user=Depends(deps.get_current_user)):
    portfolio = _get_portfolio(db, portfolio_id, current_user.id)
    tickers = [pos.ticker for pos in portfolio.positions]
    price_history = fetch_price_history(tickers)
    risk_free = portfolio.risk_free_rate or settings.default_risk_free_rate
    return portfolio_statistics(portfolio, price_history, risk_free)


@router.get("/{portfolio_id}/efficient-frontier")
def frontier(portfolio_id: int, db: Session = Depends(deps.get_db_session), current_user=Depends(deps.get_current_user)):
    portfolio = _get_portfolio(db, portfolio_id, current_user.id)
    tickers = [pos.ticker for pos in portfolio.positions]
    price_history = fetch_price_history(tickers)
    return {"frontier": efficient_frontier(price_history)}


@router.get("/status", response_model=Message)
def status() -> Message:
    return Message(message="analytics online")
