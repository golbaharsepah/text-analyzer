import unittest

from text_analyzer import (
    analyze_text,
    average_word_length,
    count_characters,
    count_sentences,
    count_words,
    most_frequent_words,
    search_keyword,
)


class TextAnalyzerTests(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(count_words("Hello, world! Python 3 is fun."), 6)

    def test_count_words_empty(self):
        self.assertEqual(count_words("  \n "), 0)

    def test_count_characters(self):
        self.assertEqual(
            count_characters("Hi there!\n"),
            {"with_spaces": 10, "without_whitespace": 8},
        )

    def test_count_sentences(self):
        self.assertEqual(count_sentences("Hello. How are you? Great!"), 3)

    def test_count_sentences_empty(self):
        self.assertEqual(count_sentences("   "), 0)

    def test_frequent_words_case_insensitive(self):
        self.assertEqual(
            most_frequent_words("Apple apple BANANA apple banana"),
            [("apple", 3), ("banana", 2)],
        )

    def test_frequent_words_limit(self):
        self.assertEqual(len(most_frequent_words("a b c d", 2)), 2)

    def test_frequent_words_negative_limit(self):
        with self.assertRaises(ValueError):
            most_frequent_words("hello", -1)

    def test_average_word_length(self):
        self.assertEqual(average_word_length("cat horse"), 4.0)

    def test_average_word_length_empty(self):
        self.assertEqual(average_word_length(""), 0.0)

    def test_search_keyword_case_insensitive(self):
        self.assertEqual(search_keyword("Hello hello HELLO", "hello"), 3)

    def test_search_phrase(self):
        self.assertEqual(search_keyword("Python is fun. Python is useful.", "Python is"), 2)

    def test_search_empty_keyword(self):
        with self.assertRaises(ValueError):
            search_keyword("some text", "  ")

    def test_analyze_text_summary(self):
        result = analyze_text("Hello world. Hello Python!")
        self.assertEqual(result["word_count"], 4)
        self.assertEqual(result["character_count"], 26)
        self.assertEqual(result["character_count_without_whitespace"], 23)
        self.assertEqual(result["sentence_count"], 2)
        self.assertEqual(result["most_frequent_words"][0], ("hello", 2))
        self.assertEqual(result["average_word_length"], 5.25)


if __name__ == "__main__":
    unittest.main()
