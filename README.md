# 🎬 IMDB Movie Recommendation System

A content-based movie recommendation system using NLP and machine learning, built with Python and Streamlit.

---

## 📌 Project Overview

This project scrapes 2024 IMDB movie data, processes storylines using NLP (TF-IDF), and recommends similar movies using Cosine Similarity through an interactive Streamlit web app.

---

## 🗂️ Project Structure

```
imdb_recommender/
│
├── scraper.py              # Selenium-based IMDB scraper
├── recommender.py          # NLP preprocessing + recommendation engine
├── app.py                  # Streamlit web application
├── generate_sample_data.py # Creates a demo CSV for quick testing
├── requirements.txt        # Python dependencies
│
├── data/
│   └── imdb_2024_movies.csv   # Scraped/sample movie dataset
│
└── model/
    └── recommender.pkl        # Serialised trained model (auto-generated)
```

---

## ⚙️ Installation

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/imdb-movie-recommender.git
cd imdb-movie-recommender

# 2. Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## 🚀 Running the Project

### Option A — Use Sample Data (Quick Start)

```bash
# Generate built-in demo dataset (50 real 2024 movies)
python generate_sample_data.py

# Train the model
python recommender.py

# Launch Streamlit app
streamlit run app.py
```

### Option B — Scrape Live IMDB Data

> Requires Chrome + ChromeDriver installed and matching versions.

```bash
# Scrape IMDB 2024 movies (~100 movies)
python scraper.py

# Train the model on scraped data
python recommender.py

# Launch app
streamlit run app.py
```

---

## 🧠 How It Works

| Step | Description |
|------|-------------|
| **Data Collection** | Selenium scrapes movie names & storylines from IMDB 2024 |
| **Text Cleaning** | NLTK removes stopwords, punctuation; lemmatises tokens |
| **Vectorisation** | TF-IDF Vectorizer (5000 features, unigrams+bigrams) converts text to numbers |
| **Similarity** | Cosine Similarity matrix computed across all movie vectors |
| **Recommendation** | Top-N most similar movies ranked by similarity score |

---

## 🖥️ App Features

- **Storyline Search** — Paste any plot description to find matching movies
- **Title Search** — Select a movie from the dataset to find similar ones
- **Dataset Explorer** — Browse and filter all movies in the dataset
- **Download Results** — Export recommendations as CSV
- **Adjustable Top-N** — Choose 1–10 recommendations via sidebar

---

## 🛠️ Tech Stack

| Category | Tools |
|----------|-------|
| Language | Python 3.10+ |
| Web Scraping | Selenium |
| NLP | NLTK, Scikit-learn (TF-IDF) |
| ML | Cosine Similarity |
| Web App | Streamlit |
| Data | Pandas, NumPy |

---

## 📊 Sample Output

**Input:** _"A young warrior discovers his destiny and fights against an evil empire to bring peace to the galaxy."_

| Rank | Movie | Similarity |
|------|-------|------------|
| #1 | Kingdom of the Planet of the Apes | 68.2% |
| #2 | Dune: Part Two | 61.5% |
| #3 | Mufasa: The Lion King | 54.3% |
| #4 | Furiosa: A Mad Max Saga | 49.7% |
| #5 | Gladiator II | 47.1% |

---

## 📋 PEP 8 Compliance

All code follows [PEP 8](https://www.python.org/dev/peps/pep-0008/) standards:
- 4-space indentation
- Snake_case naming
- Docstrings on all public functions and classes
- Max 99 chars per line

---

## 📝 License

MIT License — free to use and modify.
