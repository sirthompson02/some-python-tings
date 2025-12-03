import React from 'react'
import { PolarAngleAxis, PolarGrid, PolarRadiusAxis, Radar, RadarChart, Tooltip } from 'recharts'
import { PortfolioShape } from '../types/metrics'

interface Props {
  portfolio: PortfolioShape
}

const PortfolioRadar: React.FC<Props> = ({ portfolio }) => {
  const data = [
    { metric: 'Return', value: portfolio.expectedReturn },
    { metric: 'Volatility', value: portfolio.volatility },
    { metric: 'Sharpe', value: portfolio.sharpe },
    { metric: 'Drawdown', value: Math.abs(portfolio.drawdown) },
    { metric: 'Concentration', value: portfolio.concentration },
    { metric: 'Skewness', value: portfolio.skewness },
  ]

  return (
    <RadarChart cx="50%" cy="50%" outerRadius="80%" width={400} height={280} data={data}>
      <PolarGrid stroke="#1f2937" />
      <PolarAngleAxis dataKey="metric" stroke="#94a3b8" />
      <PolarRadiusAxis stroke="#94a3b8" />
      <Radar name="Portfolio" dataKey="value" stroke="#22d3ee" fill="#22d3ee" fillOpacity={0.4} />
      <Tooltip wrapperStyle={{ backgroundColor: '#0f172a', border: '1px solid #22d3ee' }} />
    </RadarChart>
  )
}

export default PortfolioRadar
