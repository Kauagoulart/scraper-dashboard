# 📚 Book Scraper Dashboard

Dashboard que coleta livros do site [books.toscrape.com](https://books.toscrape.com) e exibe título, capa, preço e avaliação em uma interface web.

## Tecnologias

**Backend:** Python, FastAPI, BeautifulSoup4  
**Frontend:** React, Vite, CSS

## Como rodar

### Pré-requisitos
- Python 3.10+
- Node.js 18+

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

API disponível em `http://localhost:8000`  
Documentação automática em `http://localhost:8000/docs`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

App disponível em `http://localhost:5173`

## Estrutura

```
scraper-dashboard/
├── backend/
│   ├── main.py
│   ├── scraper.py
│   ├── routes/
│   │   └── news.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── main.jsx
│   │   ├── index.css
│   │   └── services/
│   │       └── api.js
│   └── package.json
└── README.md
```
