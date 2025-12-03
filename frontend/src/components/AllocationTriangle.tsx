import React, { useMemo } from 'react'
import { AssetPoint } from '../types/metrics'

interface Props {
  assets: AssetPoint[]
}

const width = 400
const height = 320
const padding = 40

const toBarycentric = (weight: number, risk: number, returnValue: number) => {
  const total = weight + risk + returnValue || 1
  const a = weight / total
  const b = risk / total
  const c = returnValue / total
  const x = (width - 2 * padding) * (0.5 * (2 * b + c)) + padding
  const y = (height - 2 * padding) * (Math.sqrt(3) / 2 * c) + padding
  return { x, y }
}

const AllocationTriangle: React.FC<Props> = ({ assets }) => {
  const points = useMemo(
    () =>
      assets.map(asset => ({
        ...asset,
        coords: toBarycentric(asset.weight, asset.risk, asset.return),
      })),
    [assets],
  )

  return (
    <svg width={width} height={height} className="bg-slate-950 border border-slate-800 rounded-lg">
      <polygon
        points={`${padding},${height - padding} ${width - padding},${height - padding} ${(width - 2 * padding) / 2 + padding},${padding}`}
        fill="none"
        stroke="#334155"
        strokeWidth={1}
      />
      <text x={padding - 12} y={height - padding + 14} fill="#94a3b8" fontSize={12}>
        Liquidity
      </text>
      <text x={width - padding - 32} y={height - padding + 14} fill="#94a3b8" fontSize={12}>
        Risk
      </text>
      <text x={width / 2 - 20} y={padding - 12} fill="#94a3b8" fontSize={12}>
        Return
      </text>
      {points.map(point => (
        <g key={point.ticker}>
          <circle cx={point.coords.x} cy={height - point.coords.y} r={6 + point.weight * 8} fill="#22d3ee" opacity={0.65} />
          <text x={point.coords.x + 8} y={height - point.coords.y} fill="#e2e8f0" fontSize={12}>
            {point.ticker}
          </text>
        </g>
      ))}
    </svg>
  )
}

export default AllocationTriangle
