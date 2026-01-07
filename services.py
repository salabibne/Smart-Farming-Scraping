from sqlmodel import Session
from models import  ProductPriceFromMarket
from database import engine





def save_product_price_from_market(items: list[dict], category_id: str):
    with Session(engine) as session:
        for item in items:
            session.add(ProductPriceFromMarket(**item, category_id=category_id))
        session.commit()
