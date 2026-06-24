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

def search_papers(query, top_k=3):

    q = vectorizer.transform([query])

    scores = cosine_similarity(
        q,
        X
    )[0]

    top_idx = scores.argsort()[-top_k:][::-1]

    results = []

    for idx in top_idx:

        results.append({

            "paper":
            df.iloc[idx]["filename"],

            "score":
            float(scores[idx]),

            "text":
            str(df.iloc[idx]["text"])[:2000]

        })

    return results


if __name__ == "__main__":

    query = input("Question: ")

    results = search_papers(query)

    print()

    for r in results:

        print("=" * 80)

        print(r["paper"])

        print()

        print(r["text"][:1000])

        print()
