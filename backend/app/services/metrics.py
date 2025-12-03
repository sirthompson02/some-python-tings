from __future__ import annotations

from datetime import datetime
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd
import yfinance as yf
from scipy.optimize import minimize

from app.core.config import get_settings
from app.models.portfolio import Portfolio

settings = get_settings()


def fetch_price_history(tickers: List[str], period: str = "1y") -> pd.DataFrame:
    data = yf.download(tickers=tickers, period=period, interval="1d", auto_adjust=True, progress=False)
    if isinstance(data, pd.DataFrame) and "Adj Close" in data.columns:
        prices = data["Adj Close"]
    else:
        prices = data
    return prices.dropna(how="all")


def compute_daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    return prices.pct_change().dropna()


def annualize_return(daily_returns: pd.Series) -> float:
    mean_daily = daily_returns.mean()
    return (1 + mean_daily) ** 252 - 1


def annualize_volatility(daily_returns: pd.Series) -> float:
    return daily_returns.std() * np.sqrt(252)


def sharpe_ratio(daily_returns: pd.Series, risk_free_rate: float) -> float:
    excess = daily_returns - risk_free_rate / 252
    vol = annualize_volatility(excess)
    if vol == 0:
        return 0.0
    return annualize_return(excess) / vol


def max_drawdown(prices: pd.Series) -> float:
    cumulative_max = prices.cummax()
    drawdowns = (prices - cumulative_max) / cumulative_max
    return drawdowns.min()


def portfolio_statistics(portfolio: Portfolio, price_history: pd.DataFrame, risk_free_rate: float) -> Dict:
    weights, tickers, cost_bases = [], [], []
    for position in portfolio.positions:
        weights.append(position.quantity)
        tickers.append(position.ticker)
        cost_bases.append(position.cost_basis)

    prices = price_history[tickers]
    returns = compute_daily_returns(prices)
    weights_array = np.array(weights)
    weights_norm = weights_array / weights_array.sum()

    portfolio_return = float(np.dot(returns.mean() * 252, weights_norm))
    portfolio_volatility = float(np.sqrt(weights_norm.T @ (returns.cov() * 252) @ weights_norm))
    sharpe = (portfolio_return - risk_free_rate) / portfolio_volatility if portfolio_volatility else 0.0

    eigenvalues, eigenvectors = np.linalg.eigh(returns.cov() * 252)

    covariance_matrix = returns.cov() * 252
    correlation_matrix = returns.corr()

    price_snapshot = prices.iloc[-1]
    current_values = weights_array * price_snapshot.values
    cost = np.array(cost_bases) * weights_array
    pnl = current_values - cost

    asset_stats = []
    for idx, ticker in enumerate(tickers):
        asset_return = annualize_return(returns[ticker])
        asset_vol = annualize_volatility(returns[ticker])
        asset_sharpe = sharpe_ratio(returns[ticker], risk_free_rate)
        asset_stats.append(
            {
                "ticker": ticker,
                "weight": float(weights_norm[idx]),
                "current_value": float(current_values[idx]),
                "pnl": float(pnl[idx]),
                "annualized_return": float(asset_return),
                "annualized_volatility": float(asset_vol),
                "sharpe": float(asset_sharpe),
                "max_drawdown": float(max_drawdown(prices[ticker])),
            }
        )

    return {
        "portfolio": {
            "expected_return": portfolio_return,
            "volatility": portfolio_volatility,
            "sharpe": sharpe,
            "eigenvalues": eigenvalues.tolist(),
            "eigenvectors": eigenvectors.tolist(),
        },
        "assets": asset_stats,
        "correlation_matrix": correlation_matrix.to_dict(),
        "covariance_matrix": covariance_matrix.to_dict(),
    }


def efficient_frontier(prices: pd.DataFrame, bounds: Tuple[float, float] = (0.0, 1.0), points: int = 25):
    returns = compute_daily_returns(prices)
    mean_returns = returns.mean() * 252
    cov_matrix = returns.cov() * 252
    num_assets = len(mean_returns)

    def portfolio_performance(weights):
        portfolio_return = np.dot(weights, mean_returns)
        portfolio_volatility = np.sqrt(weights.T @ cov_matrix @ weights)
        return portfolio_return, portfolio_volatility

    def min_variance(target_return):
        constraints = (
            {"type": "eq", "fun": lambda x: np.sum(x) - 1},
            {"type": "eq", "fun": lambda x: portfolio_performance(x)[0] - target_return},
        )
        bounds_seq = tuple(bounds for _ in range(num_assets))
        result = minimize(
            lambda x: portfolio_performance(x)[1],
            num_assets * [1 / num_assets],
            bounds=bounds_seq,
            constraints=constraints,
        )
        return result.x

    target_returns = np.linspace(mean_returns.min(), mean_returns.max(), points)
    frontier = []
    for target in target_returns:
        weights = min_variance(target)
        ret, vol = portfolio_performance(weights)
        frontier.append({"return": float(ret), "volatility": float(vol), "weights": weights.tolist()})

    return frontier
