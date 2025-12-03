import React from 'react'
import { CartesianGrid, Line, Scatter, ScatterChart, Tooltip, XAxis, YAxis, ZAxis } from 'recharts'
import { AssetPoint, FrontierPoint } from '../types/metrics'

interface Props {
  assets: AssetPoint[]
  frontier: FrontierPoint[]
}

const RiskReturnPlane: React.FC<Props> = ({ assets, frontier }) => {
  return (
    <ScatterChart width={760} height={340} margin={{ top: 20, right: 20, bottom: 20, left: 20 }}>
      <CartesianGrid stroke="#1f2937" />
      <XAxis type="number" dataKey="volatility" name="Volatility" stroke="#94a3b8" tickFormatter={v => `${(v * 100).toFixed(0)}%`} />
      <YAxis type="number" dataKey="return" name="Return" stroke="#94a3b8" tickFormatter={v => `${(v * 100).toFixed(0)}%`} />
      <ZAxis type="number" dataKey="weight" range={[100, 600]} />
      <Tooltip cursor={{ strokeDasharray: '3 3' }} wrapperStyle={{ backgroundColor: '#0f172a', border: '1px solid #22d3ee' }} />
      <Scatter name="Assets" data={assets} fill="#22d3ee" />
      <Line type="monotone" dataKey="return" data={frontier} stroke="#f43f5e" dot={false} />
    </ScatterChart>
  )
}

export default RiskReturnPlane
