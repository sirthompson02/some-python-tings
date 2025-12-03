export type AssetPoint = {
  ticker: string
  weight: number
  return: number
  volatility: number
  sharpe: number
  risk: number
}

export type PortfolioShape = {
  expectedReturn: number
  volatility: number
  sharpe: number
  drawdown: number
  concentration: number
  skewness: number
}

export type FrontierPoint = {
  return: number
  volatility: number
}
