"""Day 5 practice - embeddings: meaning as vectors, cosine as comparison.

Pure Python, nothing to install. The toy embeddings below have 3
dimensions you can read: [animal/food-ish, study/tech-ish, happy-ish].
Real models learn hundreds of dimensions you cannot read, but the
math you write here is identical.

Complete the 3 TODOs yourself, then run this file. Success = the
paraphrase query ("glad") finds the "happy" sentence even though
they share no word - exactly where Bag of Words scored 0 yesterday.
"""

import math

# Toy word embeddings: close meanings -> close vectors.
EMBEDDINGS = {
    "cat": [0.9, 0.0, 0.2],
    "dog": [0.8, 0.1, 0.3],
    "fish": [0.7, 0.0, 0.0],
    "eats": [0.5, 0.0, 0.1],
    "studies": [0.0, 0.9, 0.1],
    "machine": [0.0, 0.8, 0.0],
    "learning": [0.1, 0.9, 0.2],
    "data": [0.0, 0.7, 0.0],
    "happy": [0.1, 0.1, 0.9],
    "glad": [0.1, 0.0, 0.85],   # synonym of happy, different word
    "sad": [0.1, 0.1, -0.8],    # same topic, opposite feeling
}


def cosine(a, b):
    """Cosine similarity. Return 0.0 if either vector is all zeros."""
    # TODO 1: copy your cosine from day4_practice.py
    raise NotImplementedError


def sentence_embedding(tokens, embeddings):
    """Average the vectors of the tokens that exist in embeddings.

    Ignore unknown tokens. Return a zero vector (same length as the
    embeddings) if none of the tokens are known.
    """
    # TODO 2: sum known vectors dimension by dimension, divide by count
    raise NotImplementedError


def most_similar(query, sentences, embeddings):
    """Return (sentence, score) for the sentence closest to query."""
    # TODO 3: embed the query and each sentence, keep the best cosine
    raise NotImplementedError


if __name__ == "__main__":
    sentences = [
        "the cat eats the fish",
        "omar studies machine learning",
        "i feel happy today",
    ]

    # "glad" shares no word with "happy" - BoW would score this 0.
    best, score = most_similar("glad", sentences, EMBEDDINGS)
    print("query 'glad' ->", best, round(score, 3))  # expect the happy sentence

    # In this toy, "sad" points the opposite way from "happy", so
    # cosine is strongly negative. Real models often place antonyms
    # closer than this, because they appear in similar contexts -
    # embeddings measure closeness of usage, not truth.
    happy_vec = sentence_embedding(["happy"], EMBEDDINGS)
    sad_vec = sentence_embedding(["sad"], EMBEDDINGS)
    print("happy vs sad:", round(cosine(happy_vec, sad_vec), 3))

    # Bonus: pip install sentence-transformers, embed the same
    # sentences with all-MiniLM-L6-v2, and compare the rankings.
