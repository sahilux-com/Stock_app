# Stock Analysis App

A starter full-stack application for viewing Indian company financial data. The backend is a Python FastAPI service, and the planned mobile client is an iOS SwiftUI app. This version uses fictional mock data only; it does not scrape NSE or provide investment advice.

## Project structure

```text
backend/  FastAPI service and mock company data
ios/      SwiftUI integration notes and future client workspace
docs/     Product scope and data conventions
```

## Run the backend

```bash
cd stock-analysis-app/backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the generated API documentation. See [backend/README.md](backend/README.md) for endpoint examples.

## SwiftUI API consumption

The SwiftUI client will call `GET /companies/{symbol}` with `URLSession`, decode the JSON into a `Codable` company model, and render the metrics in native views. It should represent loading, loaded, empty, and API error states explicitly. During simulator development, the client can connect to the backend at `http://127.0.0.1:8000`.

## Roadmap

1. Create the Xcode project and SwiftUI company-detail screen.
2. Add company search and comparison views.
3. Introduce historical quarters and trend charts.
4. Add a persistence layer when product requirements justify one.
5. Integrate a licensed or official financial-data source with attribution and caching.
6. Add watchlists and authentication only when user accounts are needed.

Database storage, authentication, and NSE scraping are intentionally outside this starter's scope.
