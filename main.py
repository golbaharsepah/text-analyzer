"""Command-line interface for Text Analyzer."""

from text_analyzer import analyze_text, search_keyword


def main():
    print("Text Analyzer")
    print("Enter your text. Submit an empty line when you are finished.")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if not line:
            break
        lines.append(line)

    text = "\n".join(lines)
    if not text.strip():
        print("No text was entered.")
        return

    result = analyze_text(text)
    print("\nAnalysis")
    print(f"Words: {result['word_count']}")
    print(f"Characters (including spaces): {result['character_count']}")
    print("Characters (excluding whitespace): "
          f"{result['character_count_without_whitespace']}")
    print(f"Sentences (estimated): {result['sentence_count']}")
    print(f"Average word length: {result['average_word_length']:.2f}")

    print("\nMost frequent words:")
    if result["most_frequent_words"]:
        for word, count in result["most_frequent_words"]:
            print(f"- {word}: {count}")
    else:
        print("- None")

    keyword = input("\nEnter a word or phrase to search (or press Enter to skip): ")
    if keyword.strip():
        print(f'"{keyword}" appears {search_keyword(text, keyword)} time(s).')


if __name__ == "__main__":
    main()
