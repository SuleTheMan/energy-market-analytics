from datetime import datetime
from pydantic import BaseModel


class PriceResponse(BaseModel):
    timestamp: datetime
    bidding_zone: str
    price: float
    unit: str


class StatisticsResponse(BaseModel):
    bidding_zone: str
    number_of_records: int
    minimum_price: float
    maximum_price: float
    average_price: float
    negative_price_intervals: int
    unit: str