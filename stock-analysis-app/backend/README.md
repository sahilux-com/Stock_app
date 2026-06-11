# Backend

FastAPI service that exposes mock quarterly financial data for five Indian companies. All monetary figures are illustrative and expressed in INR crore.

## Requirements

- Python 3.10 or newer

## Run locally

From the `backend` directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive documentation is available at `http://127.0.0.1:8000/docs`.

## Endpoints

- `GET /health` returns service status.
- `GET /companies/{symbol}` returns mock financial data for `AMARAJABAT`, `TCS`, `RELIANCE`, `HDFCBANK`, or `INFY`.

Example:

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/companies/TCS
```

Symbols are case-insensitive. An unknown symbol returns HTTP 404 with the available mock symbols.
