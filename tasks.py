import asyncio
from scraper import scrape_products as scrape_corn_prices
from services import save_product_price_from_market as save_corn_data

def scrape_and_save(payload):
    requestedObj = payload.dict()
    data = scrape_corn_prices(product_list=[requestedObj["name"].lower()])
    print(data)
    save_corn_data(data, category_id=requestedObj["id"])

# async def run_scraper_background(payload):
#     loop = asyncio.get_running_loop()
#     await loop.run_in_executor(None, scrape_and_save, payload)

def run_scraper_background(payload):
    """
    MUST be sync for BackgroundTasks
    """
    asyncio.run(_run(payload))

async def _run(payload):
    loop = asyncio.get_running_loop()
    await loop.run_in_executor(None, scrape_and_save, payload)