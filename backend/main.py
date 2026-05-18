from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import news

app = FastAPI(title="Scraper Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # endereço do Vite
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(news.router, prefix="/api/news", tags=["news"])