from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel
from database import engine
from tasks import run_scraper_background
from models import ScrapRequest


origins = [
    "http://localhost:3000",   # Common for React/Vue local development
    "http://localhost:3001",   # Common for React/Vue local development
    "127.0.0.1:3000",
    "127.0.0.1:3001",
    # Your production frontend
]
app = FastAPI(title="Corn Market Scraper 🌽")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.post("/scraping/product")
async def scrape_corn(background_tasks: BackgroundTasks,payload: ScrapRequest):
    background_tasks.add_task(run_scraper_background, payload)

    return {
        "status": "started",
        "message": "Product information scraping started in background",
        "data":payload.dict()
    }


   
   
    
