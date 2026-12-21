#!/usr/bin/env python3
"""Count how many times each word appears in a text (case-insensitive)."""


def word_frequencies(text):
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        counts[word] += 1
    return counts


def most_common(text):
    counts = word_frequencies(text)
    return max(counts, key=counts.get)


if __name__ == "__main__":
    sample = "The cat sat. The cat ran! A dog sat."
    print(word_frequencies(sample))
    print(most_common(sample))
    print(most_common(""))
