"""Load the Russian-classics corpus into memory and print basic statistics.

Variables to be used in other scripts:
  documents : list[str]   passages of about 200 words (the text we search)
  ds        : list[dict]  one record per passage, same order as documents:
                          {"author", "book", "book_id", "idx"}
"""
from pathlib import Path

import requests

# Project Gutenberg ebook id: (author, title)
BOOKS = {
    2554: ("Dostoevsky", "Crime and Punishment"),
    28054: ("Dostoevsky", "The Brothers Karamazov"),
    2638: ("Dostoevsky", "The Idiot"),
    600: ("Dostoevsky", "Notes from Underground"),
    1399: ("Tolstoy", "Anna Karenina"),
    2600: ("Tolstoy", "War and Peace"),
    30723: ("Turgenev", "Fathers and Children"),
    1081: ("Gogol", "Dead Souls"),
    13415: ("Chekhov", "The Lady with the Dog and Other Stories"),
}
RAW = Path(__file__).parent / "data" / "raw"
PASSAGE_WORDS = 200  # target length of one document


def fetch_gutenberg(book_id):
    """Download one book to data/raw/<id>.txt, unless it is already there."""
    RAW.mkdir(parents=True, exist_ok=True)
    path = RAW / f"{book_id}.txt"
    if not path.exists():
        url = f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.txt"
        print(f"Downloading {url}")
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        path.write_bytes(r.content)
    text = path.read_text(encoding="utf-8-sig")
    return text.replace("\r\n", "\n")  # some books use Windows line endings


def strip_gutenberg(text):
    """Keep only the book: drop the Project Gutenberg header and licence."""
    start = text.find("*** START OF")
    if start != -1:
        text = text[text.find("\n", start) + 1:]
    end = text.find("*** END OF")
    if end != -1:
        text = text[:end]
    return text


def split_passages(text):
    """Join paragraphs until a passage has at least PASSAGE_WORDS words."""
    passages, current, n_words = [], [], 0
    for paragraph in text.split("\n\n"):
        words = paragraph.split()
        if len(words) < 5 or paragraph.isupper():  # skip headings and tables of contents
            continue
        current.append(" ".join(words))
        n_words += len(words)
        if n_words >= PASSAGE_WORDS:
            passages.append(" ".join(current))
            current, n_words = [], 0
    if current:
        passages.append(" ".join(current))
    return passages


documents, ds = [], []
for book_id, (author, title) in BOOKS.items():
    text = strip_gutenberg(fetch_gutenberg(book_id))
    for idx, passage in enumerate(split_passages(text)):
        documents.append(passage)
        ds.append({"author": author, "book": title, "book_id": book_id, "idx": idx})

n_tokens = sum(len(d.split()) for d in documents)
print(f"Loaded {len(documents)} documents")
print(f"{len(documents)} documents, {n_tokens} tokens, "
      f"{n_tokens // len(documents)} tokens/doc on average")
