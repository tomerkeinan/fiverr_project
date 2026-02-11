from pydantic import BaseModel
from typing import List

class LinkCreate(BaseModel):
    original_url: str
    seller_id: str

class LinkResponse(BaseModel):
    short_code: str
    original_url: str
    seller_id: str

class MonthlyStat(BaseModel):
    month: str
    count: int

class LinkStats(BaseModel):
    short_code: str
    original_url: str
    total_clicks: int
    total_earnings: float
    monthly_stats: List[MonthlyStat]
