import React from 'react'
import PortfolioRadar from './components/PortfolioRadar'
import AllocationTriangle from './components/AllocationTriangle'
import RiskReturnPlane from './components/RiskReturnPlane'
import { useMockMetrics } from './hooks/useMockMetrics'

const App: React.FC = () => {
  const { portfolio, assets, frontier } = useMockMetrics()

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 font-sans">
      <header className="border-b border-slate-800 p-6">
        <h1 className="text-2xl font-semibold">Quant Excalibur</h1>
        <p className="text-slate-400">Geometric portfolio intelligence built for investors, tacticians, and quants.</p>
      </header>
      <main className="p-6 grid grid-cols-1 lg:grid-cols-2 gap-6">
        <section className="bg-slate-900 rounded-xl border border-slate-800 p-4 shadow-lg shadow-cyan-500/10">
          <h2 className="text-lg mb-2">Portfolio Shape Radar</h2>
          <PortfolioRadar portfolio={portfolio} />
        </section>
        <section className="bg-slate-900 rounded-xl border border-slate-800 p-4 shadow-lg shadow-cyan-500/10">
          <h2 className="text-lg mb-2">Triangular Allocation Map</h2>
          <AllocationTriangle assets={assets} />
        </section>
        <section className="bg-slate-900 rounded-xl border border-slate-800 p-4 shadow-lg shadow-cyan-500/10 lg:col-span-2">
          <h2 className="text-lg mb-2">Risk-Return Plane</h2>
          <RiskReturnPlane assets={assets} frontier={frontier} />
        </section>
      </main>
    </div>
  )
}

export default App
