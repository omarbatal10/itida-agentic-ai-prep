"""Day 4 practice - NLP basics: tokenize, vocab, bag of words, cosine.

Pure Python, nothing to install. Complete the 4 TODOs yourself,
then run this file. Success = the three similarity checks print
1.0, 0.0, and something in between.
"""

import math
import string


def tokenize(text):
    """Lowercase, drop punctuation, split on whitespace.

    Example: tokenize("Hello, World!") -> ["hello", "world"]
    """
    # TODO 1: your code here
    raise NotImplementedError


def build_vocab(sentences):
    """Map every distinct token to an index, sorted alphabetically.

    Sorting keeps the indices identical on every run.
    Example: build_vocab(["b a", "a c"]) -> {"a": 0, "b": 1, "c": 2}
    """
    # TODO 2: collect tokens from all sentences, sort, enumerate
    raise NotImplementedError


def vectorize(tokens, vocab):
    """Count vector: position i = how often vocab word i appears."""
    # TODO 3: start from zeros of len(vocab), add 1 per token
    raise NotImplementedError


def cosine(a, b):
    """Cosine similarity between two count vectors.

    dot(a, b) / (||a|| * ||b||). Return 0.0 if either vector is all zeros.
    """
    # TODO 4: your code here
    raise NotImplementedError


if __name__ == "__main__":
    sentences = [
        "the cat eats the fish",
        "the fish eats the cat",          # same words, different meaning
        "omar studies machine learning",
        "machine learning needs data and practice",
    ]

    vocab = build_vocab(sentences)
    print("vocab size:", len(vocab))

    vectors = [vectorize(tokenize(s), vocab) for s in sentences]

    print("same words, swapped order:", cosine(vectors[0], vectors[1]))  # expect ~1.0
    print("no shared words:         ", cosine(vectors[0], vectors[2]))  # expect 0.0
    print("some shared words:       ", cosine(vectors[2], vectors[3]))  # expect between

    # Bonus: try two Arabic sentences with the same words reordered.
    # What do you get, and why?
