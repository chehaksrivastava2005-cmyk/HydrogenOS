import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv(
    "knowledge_base/processed/papers.csv"
)

vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=5000
)

X = vectorizer.fit_transform(
    df["text"].fillna("")
)

def research_answer(query):

    q = vectorizer.transform([query])

    scores = cosine_similarity(
        q,
        X
    )[0]

    best = scores.argmax()

    paper = df.iloc[best]["filename"]

    text = str(
        df.iloc[best]["text"]
    )[:3000]

    return {
        "paper": paper,
        "excerpt": text
    }
