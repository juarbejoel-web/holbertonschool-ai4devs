#!/usr/bin/env python3
"""Count how many times each word appears in a text (case-insensitive)."""
from collections import Counter


def word_frequencies(text):
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if not word:          # manual tweak: skip punctuation-only tokens
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def word_frequencies_counter(text):
    """Alternative fix: collections.Counter."""
    words = (w.strip(".,!?;:") for w in text.lower().split())
    return dict(Counter(w for w in words if w))


def most_common(text):
    counts = word_frequencies(text)
    if not counts:            # manual tweak: max() of empty dict raised
        return None
    return max(counts, key=counts.get)


if __name__ == "__main__":
    sample = "The cat sat. The cat ran! A dog sat."
    expected = {"the": 2, "cat": 2, "sat": 2, "ran": 1, "a": 1, "dog": 1}
    for fn in (word_frequencies, word_frequencies_counter):
        got = fn(sample)
        assert got == expected, got
        print(f"{fn.__name__}: {got} OK")
    assert most_common(sample) == "the"
    assert most_common("") is None
    assert word_frequencies("Hi ! hi") == {"hi": 2}
    print("most_common(sample) ->", most_common(sample), "OK")
    print("most_common('') ->", most_common(""), "OK")
    print("word_frequencies('Hi ! hi') ->", word_frequencies("Hi ! hi"), "OK")
