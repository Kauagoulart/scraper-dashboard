import requests
from bs4 import BeautifulSoup
from datetime import datetime

BASE_URL = "https://books.toscrape.com"

def scrape_books() -> list[dict]:
    response = requests.get(BASE_URL, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    books = []
    for article in soup.select("article.product_pod"):
        title = article.select_one("h3 > a")["title"]
        price = article.select_one(".price_color").text.strip()
        rating = article.select_one("p.star-rating")["class"][1]
        img_src = article.select_one("img.thumbnail")["src"]

        # a URL da imagem começa com "catalogue/..." então precisamos montar ela
        img_url = f"{BASE_URL}/{img_src.replace('../', '')}"

        books.append({
            "title": title,
            "price": float(price.replace("Â£", "").replace("£", "")),
            "rating": rating,
            "img_url": img_url,
            "scraped_at": datetime.now().isoformat(),
        })

    return books