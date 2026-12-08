"""TF-IDF search baseline.

Usage:  python baseline_search.py "your query"
"""
import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from load_corpus import documents, ds  # also prints the corpus statistics

TOP_K = 5

if len(sys.argv) < 2:
    sys.exit('Usage: python baseline_search.py "your query"')
query = sys.argv[1]

vectorizer = TfidfVectorizer(stop_words="english")
doc_matrix = vectorizer.fit_transform(documents)   # learn the vocabulary on the corpus
query_vec = vectorizer.transform([query])          # same vectorizer for the query

scores = cosine_similarity(query_vec, doc_matrix)[0]
best = scores.argsort()[::-1][:TOP_K]

print(f'Query: "{query}"\n')
for rank, i in enumerate(best, 1):
    d = ds[i]
    print(f"{rank}. (score {scores[i]:.3f}) {d['author']}, {d['book']} #{d['idx']} - "
          f"{documents[i][:150]}...\n")
