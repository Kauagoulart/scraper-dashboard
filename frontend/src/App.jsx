import { useEffect, useState } from "react";
import { fetchNews } from "./services/api";
import "./App.css";

const RATING_STARS = {
  One: 1,
  Two: 2,
  Three: 3,
  Four: 4,
  Five: 5,
};

export default function App() {
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchNews()
      .then((data) => setBooks(data.items))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="app">
      <header className="header">
        <h1>📚 Book Prices</h1>
        <p className="subtitle">{books.length} livros encontrados</p>
      </header>

      {loading ? (
        <p className="loading">Carregando livros...</p>
      ) : (
        <div className="grid">
          {books.map((book, i) => (
            <div className="card" key={i}>
              <div className="card-img-wrap">
                <img src={book.img_url} alt={book.title} />
              </div>
              <div className="card-body">
                <p className="card-title">{book.title}</p>
                <div className="card-footer">
                  <span className="price">£{book.price.toFixed(2)}</span>
                  <span className="stars">
                    {"★".repeat(RATING_STARS[book.rating])}
                    {"☆".repeat(5 - RATING_STARS[book.rating])}
                  </span>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
