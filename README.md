# Russian Classics Companion

A search-and-classification app over Russian novels in English translation: find scenes by meaning, predict the author of a passage, and extract characters and places.

## Corpus
- Source: Project Gutenberg (https://www.gutenberg.org), public-domain English translations of Dostoevsky, Tolstoy, Turgenev, Gogol and Chekhov.
- Size: 9 books, cut into 7 488 passages of about 200 words (2 032 620 tokens, 271 tokens per passage on average)
- Why I chose it: free to use, author labels for free, and I read these novels in Russian, so I can judge the search results myself.

### Books in the corpus

| Gutenberg ID | Author | Title | Translator |
|---|---|---|---|
| [2554](https://www.gutenberg.org/ebooks/2554) | Fyodor Dostoevsky | Crime and Punishment | Constance Garnett |
| [28054](https://www.gutenberg.org/ebooks/28054) | Fyodor Dostoevsky | The Brothers Karamazov | Constance Garnett |
| [2638](https://www.gutenberg.org/ebooks/2638) | Fyodor Dostoevsky | The Idiot | Eva Martin |
| [600](https://www.gutenberg.org/ebooks/600) | Fyodor Dostoevsky | Notes from the Underground | not named in the Gutenberg file |
| [1399](https://www.gutenberg.org/ebooks/1399) | Leo Tolstoy | Anna Karenina | Constance Garnett |
| [2600](https://www.gutenberg.org/ebooks/2600) | Leo Tolstoy | War and Peace | Louise and Aylmer Maude |
| [30723](https://www.gutenberg.org/ebooks/30723) | Ivan Turgenev | Fathers and Children | Constance Garnett |
| [1081](https://www.gutenberg.org/ebooks/1081) | Nikolai Gogol | Dead Souls | D. J. Hogarth |
| [13415](https://www.gutenberg.org/ebooks/13415) | Anton Chekhov | The Lady with the Dog and Other Stories | Constance Garnett |

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python load_corpus.py                       # downloads the books to data/raw/ (first run only) and prints corpus statistics
python baseline_search.py "your query"      # TF-IDF search: top 5 passages

ollama pull qwen2.5:1.5b                    # local LLM (install Ollama from https://ollama.com/download first)
python llm_check.py "your question"         # ask the local LLM from Python
```

Notes with test queries and the LLM "time capsule" are in `notes/week_1.md`.

## Week 1 Progress
I set up the repository with a virtual environment, a corpus loader, a TF-IDF search baseline and a local LLM (qwen2.5:1.5b with Ollama) that I call from Python. My corpus is nine Russian novels and story collections in English translation from Project Gutenberg, cut into 7 488 passages of about 200 words. The baseline works when the query uses the words of the translation ("Raskolnikov axe pawnbroker" finds the murder scene), but fails on a paraphrase: for "a woman throws a bundle of money into the fire" the real scene in The Idiot only ranks 64th, because the book says "packet of bank-notes". One real problem: gutenberg.org answered `504 Server Error: Gateway Time-out` for one of the books (ebook 13415), so the loader keeps already downloaded books in `data/raw/` and only downloads the missing ones when I run it again. I also found that my `.gitignore` did not ignore `data/`, because a `#` comment written on the same line becomes part of the pattern, so I moved the comment to its own line.
