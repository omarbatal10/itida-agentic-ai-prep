"""Day 6 practice - attention: each word looks at the others.

Pure Python, nothing to install. Toy 2-D embeddings where dimension 0
is roughly "person-ish" and dimension 1 is "study/tech-ish". We
simplify Q = K = V = the embedding itself; real Transformers learn a
separate matrix for each, but the math you write here is identical.

Complete the 3 TODOs yourself, then run this file. Success = the
query "he" puts most of its weight on "omar" (~0.88), while "it"
splits its weight between "studies" and "ai" - attention is a soft
distribution, not a single hard choice.
"""

import math

EMBEDDINGS = {
    "omar": [2.0, 0.0],
    "studies": [0.0, 2.0],
    "ai": [0.0, 1.8],
    "he": [2.0, 0.1],   # pronoun pointing back at a person
    "it": [0.1, 2.0],   # pronoun pointing back at a thing/topic
}


def dot(a, b):
    """Dot product of two equal-length vectors."""
    # TODO 1: sum of pairwise products
    raise NotImplementedError


def softmax(scores):
    """Turn scores into weights that sum to 1.

    Subtract the max score before exp() for numerical stability -
    the result is identical, the numbers stay manageable.
    """
    # TODO 2: stable softmax
    raise NotImplementedError


def attention(query, keys, values):
    """Scaled dot-product attention for one query.

    scores = dot(query, key) / sqrt(dim) for each key, weights =
    softmax(scores), output = weighted sum of the values.
    Return (weights, output).
    """
    # TODO 3: scores, weights, weighted sum of values
    raise NotImplementedError


if __name__ == "__main__":
    context = ["omar", "studies", "ai"]
    keys = [EMBEDDINGS[w] for w in context]
    values = keys  # simplified: V = embedding, same as K here

    for pronoun in ["he", "it"]:
        weights, output = attention(EMBEDDINGS[pronoun], keys, values)
        pretty = {w: round(a, 3) for w, a in zip(context, weights)}
        print(pronoun, "->", pretty, "output:", [round(x, 3) for x in output])

    # Expected: he -> omar ~0.881 (the rest split thinly),
    #           it -> studies ~0.549, ai ~0.414, omar ~0.037.
    # The output vector for "he" should end up close to omar's
    # embedding: the pronoun's representation became "mostly Omar".
