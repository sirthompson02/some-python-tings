from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api import deps
from app.models.portfolio import Portfolio
from app.models.position import Position
from app.schemas.portfolio import PortfolioCreate, PortfolioRead
from app.schemas.position import PositionRead

router = APIRouter(prefix="/portfolios", tags=["portfolio"])


@router.post("/", response_model=PortfolioRead)
def create_portfolio(
    portfolio_in: PortfolioCreate,
    db: Session = Depends(deps.get_db_session),
    current_user=Depends(deps.get_current_user),
) -> PortfolioRead:
    portfolio = Portfolio(name=portfolio_in.name, owner_id=current_user.id, risk_free_rate=portfolio_in.risk_free_rate)
    db.add(portfolio)
    db.flush()

    for position_in in portfolio_in.positions:
        position = Position(
            ticker=position_in.ticker,
            quantity=position_in.quantity,
            cost_basis=position_in.cost_basis,
            purchase_date=position_in.purchase_date,
            portfolio=portfolio,
        )
        db.add(position)

    db.commit()
    db.refresh(portfolio)
    return portfolio


@router.get("/", response_model=List[PortfolioRead])
def list_portfolios(db: Session = Depends(deps.get_db_session), current_user=Depends(deps.get_current_user)) -> List[PortfolioRead]:
    portfolios = db.query(Portfolio).filter(Portfolio.owner_id == current_user.id).all()
    return portfolios


@router.get("/{portfolio_id}", response_model=PortfolioRead)
def get_portfolio(portfolio_id: int, db: Session = Depends(deps.get_db_session), current_user=Depends(deps.get_current_user)) -> PortfolioRead:
    portfolio = db.query(Portfolio).filter(Portfolio.id == portfolio_id, Portfolio.owner_id == current_user.id).first()
    if not portfolio:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Portfolio not found")
    return portfolio
