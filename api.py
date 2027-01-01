from datetime import date
from fastapi import FastAPI, Query, HTTPException

from database import get_connection
from models import PriceResponse, StatisticsResponse

app = FastAPI(
    title="Energy Market Analytics API",
    version="2.0.0"
)
def build_price_filter(bidding_zone, start_date, end_date):

    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=400,
            detail="Start date cannot be after end date"
        )

    query = " WHERE bidding_zone = %s"
    params = [bidding_zone.upper()]

    if start_date:
        query += """
            AND (timestamp AT TIME ZONE 'Europe/Berlin')::date >= %s
        """
        params.append(start_date)

    if end_date:
        query += """
            AND (timestamp AT TIME ZONE 'Europe/Berlin')::date <= %s
        """
        params.append(end_date)

    return query, params

@app.get("/")
def home():
    return {"message": "Energy Market Analytics API"}


@app.get("/health")
def health():
    return {"status": "running"}
@app.get("/prices", response_model=list[PriceResponse])
def get_prices(
    bidding_zone: str = "DE-LU",
    limit: int = Query(10, ge=1, le=1000),
    start_date: date | None = None,
    end_date: date | None = None
):
    query = """
        SELECT timestamp, bidding_zone, price
        FROM electricity_prices
    """

    filters, params = build_price_filter(
        bidding_zone, start_date, end_date
    )

    query += filters
    query += " ORDER BY timestamp DESC LIMIT %s;"
    params.append(limit)

    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(query, params)
            rows = cursor.fetchall()

        return [
            {
                "timestamp": row[0],
                "bidding_zone": row[1],
                "price": row[2],
                "unit": "EUR/MWh"
            }
            for row in rows
        ]

    finally:
        conn.close()
@app.get("/statistics", response_model=StatisticsResponse)
def get_statistics(
    bidding_zone: str = "DE-LU",
    start_date: date | None = None,
    end_date: date | None = None
):
    query = """
        SELECT
            COUNT(*),
            MIN(price),
            MAX(price),
            AVG(price),
            COUNT(*) FILTER (WHERE price < 0)
        FROM electricity_prices
    """

    filters, params = build_price_filter(
        bidding_zone, start_date, end_date
    )

    query += filters

    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(query, params)
            row = cursor.fetchone()

        if row[0] == 0:
            raise HTTPException(
                status_code=404,
                detail="No electricity prices found"
            )

        return {
            "bidding_zone": bidding_zone.upper(),
            "number_of_records": row[0],
            "minimum_price": round(row[1], 2),
            "maximum_price": round(row[2], 2),
            "average_price": round(row[3], 2),
            "negative_price_intervals": row[4],
            "unit": "EUR/MWh"
        }

    finally:
        conn.close()
