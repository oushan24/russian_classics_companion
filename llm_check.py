"""Check that the local LLM (Ollama) answers from Python.

Usage:
  python llm_check.py                      # default sanity-check question
  python llm_check.py "your question"      # ask anything
"""
import sys

import ollama

MODEL = "qwen2.5:1.5b"

question = sys.argv[1] if len(sys.argv) > 1 else "Explain TF-IDF in two sentences."

response = ollama.chat(
    model=MODEL,
    messages=[{"role": "user", "content": question}],
)
print(response["message"]["content"])
