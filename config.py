import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
CHROME_HEADLESS = os.getenv("CHROME_HEADLESS", "true").lower() == "true"
SCRAPE_SOURCE = os.getenv("SCRAPE_SOURCE")
