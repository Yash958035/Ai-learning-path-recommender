# app.py (made to look custom-written)
from flask import Flask, render_template, request
import sqlite3, os, pickle
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

DB = 'career_recommender.db'
VECT_FILE = 'vectorizer_custom.pkl'
CAREERS_FILE = 'careers_custom.pkl'

app = Flask(__name__)

def conn_db():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

# Load model artifacts if present
vectorizer = None
careers_data = None
if os.path.exists(VECT_FILE) and os.path.exists(CAREERS_FILE):
    with open(VECT_FILE, 'rb') as f:
        vectorizer = pickle.load(f)
    with open(CAREERS_FILE, 'rb') as f:
        careers_data = pickle.load(f)

def normalize_text(s):
    # Small helper - trim, lower and remove extra commas/spaces
    return ' '.join(s.replace(',', ' ').split()).lower()

def find_similar_careers(user_skills_text, top_k=3):
    """Return top_k careers with similarity score.
    This function feels 'manual' and straightforward (student-style implementation).
    """
    if vectorizer is None or careers_data is None:
        return []
    user = normalize_text(user_skills_text)
    uq = vectorizer.transform([user])
    # careers_data['matrix'] is a sparse matrix
    mat = careers_data['matrix']
    sim = cosine_similarity(uq, mat)[0]
    # get indices sorted by descending similarity
    idx_sorted = list((-sim).argsort())[:top_k]
    results = []
    for i in idx_sorted:
        results.append({'career': careers_data['careers'][i], 'score': float(round(sim[i], 4))})
    return results

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    name = request.form.get('name', 'Student').strip()
    email = request.form.get('email', '').strip()
    skills = request.form.get('skills', '').strip()
    if not skills:
        return render_template('index.html', error='Kuch skills likho (e.g. python, sql, html)')
    # Save user entry
    c = conn_db()
    cur = c.cursor()
    cur.execute('INSERT INTO users (name, email, skills) VALUES (?, ?, ?)', (name, email, skills))
    uid = cur.lastrowid
    c.commit()
    # Compute recommendations
    recs = find_similar_careers(skills, top_k=4)
    for r in recs:
        cur.execute('INSERT INTO recommendations (user_id, career, score) VALUES (?, ?, ?)', (uid, r['career'], r['score']))
    c.commit()
    c.close()
    return render_template('result.html', name=name, skills=skills, recs=recs)

@app.route('/admin')
def admin():
    c = conn_db()
    users = c.execute('SELECT * FROM users ORDER BY created_at DESC').fetchall()
    recs = c.execute('SELECT r.*, u.name FROM recommendations r LEFT JOIN users u ON u.id=r.user_id ORDER BY r.created_at DESC').fetchall()
    c.close()
    return render_template('admin.html', users=users, recs=recs)

if __name__ == '__main__':
    if not os.path.exists(DB):
        print('Database not found. Run create_db.py first.')
    app.run(debug=True, port=5000)
