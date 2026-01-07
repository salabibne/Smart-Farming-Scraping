from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class ProductPriceFromMarket(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    category: str
    category_id: str
    weight: str
    price: str
    source: str
    scraped_at: datetime = Field(default_factory=datetime.utcnow)


class ScrapRequest(BaseModel):
    name: str
    id: str
