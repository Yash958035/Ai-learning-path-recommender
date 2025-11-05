# train_model.py (handcrafted style)
# Simple CountVectorizer + cosine similarity approach.
import pandas as pd
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

DATA_CSV = 'data/career_data.csv'
VECT_FILE = 'vectorizer_custom.pkl'
CAREERS_FILE = 'careers_custom.pkl'

def read_data():
    df = pd.read_csv(DATA_CSV)
    df['skills'] = df['skills'].fillna('').astype(str)
    # clean tiny issues
    df['skills'] = df['skills'].str.replace('\n', ' ').str.strip()
    return df

def train_and_save():
    df = read_data()
    # CountVectorizer karke simple bag-of-words features banate hain
    vect = CountVectorizer(ngram_range=(1,2), stop_words='english')
    X = vect.fit_transform(df['skills'])
    # Save vectorizer and the matrix plus careers list
    with open(VECT_FILE, 'wb') as f:
        pickle.dump(vect, f)
    with open(CAREERS_FILE, 'wb') as f:
        pickle.dump({'careers': df['career'].tolist(), 'matrix': X}, f)
    print('Saved:', VECT_FILE, 'and', CAREERS_FILE)

if __name__ == '__main__':
    if not os.path.exists(DATA_CSV):
        print('Data file missing:', DATA_CSV)
    else:
        train_and_save()
