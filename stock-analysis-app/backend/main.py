from typing import Literal

from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel


class CompanyFinancials(BaseModel):
    symbol: str
    company_name: str
    sector: str
    market_cap_category: Literal["Large Cap", "Mid Cap"]
    latest_quarter: str
    revenue: float
    net_profit: float
    yoy_growth: float
    debt_to_equity: float
    roe: float


app = FastAPI(
    title="Indian Stock Analysis API",
    description="Mock financial data for an Indian stock analysis app.",
    version="0.1.0",
)


COMPANIES: dict[str, CompanyFinancials] = {
    "AMARAJABAT": CompanyFinancials(
        symbol="AMARAJABAT",
        company_name="Amara Raja Energy & Mobility Limited",
        sector="Auto Components",
        market_cap_category="Mid Cap",
        latest_quarter="Q4 FY2025-26",
        revenue=3280.50,
        net_profit=284.20,
        yoy_growth=11.8,
        debt_to_equity=0.08,
        roe=15.6,
    ),
    "TCS": CompanyFinancials(
        symbol="TCS",
        company_name="Tata Consultancy Services Limited",
        sector="Information Technology",
        market_cap_category="Large Cap",
        latest_quarter="Q4 FY2025-26",
        revenue=67840.00,
        net_profit=13210.00,
        yoy_growth=7.4,
        debt_to_equity=0.02,
        roe=51.2,
    ),
    "RELIANCE": CompanyFinancials(
        symbol="RELIANCE",
        company_name="Reliance Industries Limited",
        sector="Diversified",
        market_cap_category="Large Cap",
        latest_quarter="Q4 FY2025-26",
        revenue=269450.00,
        net_profit=21780.00,
        yoy_growth=9.6,
        debt_to_equity=0.41,
        roe=9.3,
    ),
    "HDFCBANK": CompanyFinancials(
        symbol="HDFCBANK",
        company_name="HDFC Bank Limited",
        sector="Banking",
        market_cap_category="Large Cap",
        latest_quarter="Q4 FY2025-26",
        revenue=86120.00,
        net_profit=18490.00,
        yoy_growth=12.1,
        debt_to_equity=7.18,
        roe=14.7,
    ),
    "INFY": CompanyFinancials(
        symbol="INFY",
        company_name="Infosys Limited",
        sector="Information Technology",
        market_cap_category="Large Cap",
        latest_quarter="Q4 FY2025-26",
        revenue=43290.00,
        net_profit=7210.00,
        yoy_growth=8.3,
        debt_to_equity=0.09,
        roe=29.4,
    ),
}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/companies/{symbol}", response_model=CompanyFinancials)
def get_company(
    symbol: str = Path(..., min_length=1, description="NSE trading symbol"),
) -> CompanyFinancials:
    normalized_symbol = symbol.strip().upper()
    company = COMPANIES.get(normalized_symbol)

    if company is None:
        raise HTTPException(
            status_code=404,
            detail={
                "error": "company_not_found",
                "message": f"No mock data found for symbol '{normalized_symbol}'.",
                "available_symbols": sorted(COMPANIES),
            },
        )

    return company
