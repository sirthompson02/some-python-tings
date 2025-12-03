from abc import ABC, abstractmethod
from typing import List

import pandas as pd
import yfinance as yf


class MarketDataProvider(ABC):
    @abstractmethod
    def historical_prices(self, tickers: List[str], period: str = "1y") -> pd.DataFrame:
        raise NotImplementedError

    @abstractmethod
    def current_prices(self, tickers: List[str]) -> pd.Series:
        raise NotImplementedError


class YFinanceProvider(MarketDataProvider):
    def historical_prices(self, tickers: List[str], period: str = "1y") -> pd.DataFrame:
        data = yf.download(tickers=tickers, period=period, interval="1d", auto_adjust=True, progress=False)
        return data["Adj Close"] if "Adj Close" in data else data

    def current_prices(self, tickers: List[str]) -> pd.Series:
        quotes = yf.Tickers(tickers)
        return pd.Series({ticker: info.info.get("regularMarketPrice") for ticker, info in quotes.tickers.items()})
