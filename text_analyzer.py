"""Core text-analysis functions for the Text Analyzer project."""

import re
from collections import Counter


def _words(text):
    """Return words containing letters or digits, allowing internal apostrophes."""
    return re.findall(r"\b[\w]+(?:['’][\w]+)*\b", text, flags=re.UNICODE)


def count_words(text):
    """Count words in text."""
    return len(_words(text))


def count_characters(text):
    """Return character counts, including and excluding whitespace."""
    return {
        "with_spaces": len(text),
        "without_whitespace": sum(not char.isspace() for char in text),
    }


def count_sentences(text):
    """Estimate sentence count using terminal punctuation."""
    return len(re.findall(r"[.!?]+(?=\\s|$)", text.strip()))


def most_frequent_words(text, limit=5):
    """Return up to `limit` (word, count) pairs, ignoring case and punctuation."""
    if limit < 0:
        raise ValueError("limit must not be negative")
    normalized = [word.casefold() for word in _words(text)]
    return Counter(normalized).most_common(limit)


def average_word_length(text):
    """Return the mean number of characters per word, or 0.0 for no words."""
    words = _words(text)
    if not words:
        return 0.0
    return sum(len(word) for word in words) / len(words)


def search_keyword(text, keyword):
    """Count case-insensitive occurrences of a word or phrase."""
    if not keyword or not keyword.strip():
        raise ValueError("keyword must not be empty")
    return len(re.findall(re.escape(keyword), text, flags=re.IGNORECASE))


def analyze_text(text, top_n=5):
    """Analyze text and return all supported statistics."""
    words = _words(text)
    characters = count_characters(text)
    return {
        "word_count": len(words),
        "character_count": characters["with_spaces"],
        "character_count_without_whitespace": characters["without_whitespace"],
        "sentence_count": count_sentences(text),
        "most_frequent_words": most_frequent_words(text, top_n),
        "average_word_length": average_word_length(text),
    }
