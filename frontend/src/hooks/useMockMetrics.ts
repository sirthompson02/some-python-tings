import { useMemo } from 'react'
import { AssetPoint, PortfolioShape } from '../types/metrics'

export const useMockMetrics = () => {
  const assets: AssetPoint[] = useMemo(
    () => [
      { ticker: 'AAPL', weight: 0.35, return: 0.18, volatility: 0.24, sharpe: 1.1, risk: 0.4 },
      { ticker: 'MSFT', weight: 0.25, return: 0.16, volatility: 0.21, sharpe: 1.0, risk: 0.38 },
      { ticker: 'TLT', weight: 0.2, return: 0.06, volatility: 0.12, sharpe: 0.5, risk: 0.15 },
      { ticker: 'GLD', weight: 0.1, return: 0.08, volatility: 0.18, sharpe: 0.6, risk: 0.2 },
      { ticker: 'CASH', weight: 0.1, return: 0.02, volatility: 0.01, sharpe: 0.2, risk: 0.05 },
    ],
    [],
  )

  const portfolio: PortfolioShape = useMemo(
    () => ({
      expectedReturn: 0.12,
      volatility: 0.18,
      sharpe: 0.75,
      drawdown: -0.12,
      concentration: 0.42,
      skewness: 0.3,
    }),
    [],
  )

  const frontier = useMemo(
    () =>
      new Array(20).fill(0).map((_, idx) => ({
        return: 0.05 + idx * 0.01,
        volatility: 0.05 + idx * 0.008,
      })),
    [],
  )

  return { assets, portfolio, frontier }
}
