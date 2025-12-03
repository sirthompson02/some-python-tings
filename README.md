# Quant Excalibur

A fastapi + React playground for a geometric portfolio analytics engine. The current snapshot includes:

- **Backend**: FastAPI, SQLAlchemy ORM, JWT auth, and quantitative analytics powered by pandas/numpy/scipy.
- **Frontend**: React + TypeScript (Vite) with D3/Recharts-inspired visuals for radar, barycentric triangle, and risk-return plane.
- **Data layer**: yfinance-backed provider with an interface for future data sources.

## Backend quickstart

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API ships with:
- `/api/auth/register` and `/api/auth/login` for JWT-based auth
- `/api/portfolios` CRUD for user portfolios & positions
- `/api/analytics/{portfolio_id}/metrics` for per-portfolio risk/return outputs
- `/api/analytics/{portfolio_id}/efficient-frontier` for an optimized frontier sketch

## Frontend quickstart

```bash
cd frontend
npm install
npm run dev
```

The React UI currently renders mocked data for the three signature visuals while the backend endpoints settle.

## Notes
- Default storage is SQLite; swap `database_url` in `backend/app/core/config.py` for Postgres later.
- Risk-free rate defaults to a dynamic-friendly placeholder but can be overridden per-portfolio.
