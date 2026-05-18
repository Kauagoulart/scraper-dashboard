from fastapi import APIRouter, HTTPException
from scraper import scrape_books

router = APIRouter()

@router.get("/")
def get_news():
    try:
        data = scrape_books()
        return {"count": len(data), "items": data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))