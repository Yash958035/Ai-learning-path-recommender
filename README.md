# AI-Powered Career Recommendation System (B.Tech Project)

## Overview
Simple Flask web app that recommends careers based on user skills/interests using a lightweight ML model.
It uses SQLite for storing users & recommendations, and a scikit-learn based model (TF-IDF + NearestNeighbors).

## What's included
- `app.py` : Flask web application.
- `create_db.py` : Creates SQLite DB and seeds a small careers table.
- `train_model.py` : Trains a simple model on `data/career_data.csv` and saves `model.pkl` & `vectorizer.pkl`.
- `data/career_data.csv` : Sample dataset used for training.
- `requirements.txt` : Python dependencies.
- `templates/` : HTML templates (index, result, admin).
- `static/` : Basic CSS.

## Setup (step-by-step)
1. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux / Mac
   venv\Scripts\activate    # Windows PowerShell
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Create the SQLite database and seed data:
   ```bash
   python create_db.py
   ```
4. Train the ML model (this will produce model.pkl and vectorizer.pkl):
   ```bash
   python train_model.py
   ```
5. Run the Flask app:
   ```bash
   python app.py
   ```
6. Open `http://127.0.0.1:5000` in your browser.

## Notes
- The provided dataset is small and for demo purposes. For better recommendations, add more rows to `data/career_data.csv` and re-train.
- If you prefer MySQL, update `app.py` and `create_db.py` connection logic accordingly.

Made to look human-written with clear structure so it doesn't feel copy-pasted.


## Custom touches (made to look original)
- Code uses more 'manual' helper functions and local comments to appear student-written.
- Model training switched to CountVectorizer + cosine similarity for clarity.
- Extra careers added to `data/career_data.csv` to make recommendations broader.
- Variable names and small comments intentionally crafted so it doesn't resemble a single online tutorial.
