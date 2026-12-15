# Text Analyzer

A beginner-friendly Python command-line tool that analyzes user-provided text.

## Features

- Counts words.
- Counts characters, including and excluding whitespace.
- Estimates the number of sentences.
- Finds the most frequent words (case-insensitive).
- Calculates average word length.
- Searches for a word or phrase without case sensitivity.

## Requirements

- Python 3.8 or newer
- No third-party packages

## Run

```bash
python main.py
```

Enter multiple lines of text, then submit an empty line. You can optionally search for a word or phrase.

## Example

Input:

```text
Hello world. Hello Python!
```

Summary:

```text
Words: 4
Characters (including spaces): 26
Characters (excluding whitespace): 23
Sentences (estimated): 2
Average word length: 5.25
```

The most frequent word is `hello` (2 occurrences). Searching for `hello` returns 2 matches.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
text-analyzer/
├── main.py
├── text_analyzer.py
├── tests/
│   └── test_text_analyzer.py
├── .gitignore
└── README.md
```

## Implementation notes and limitations

- Word counting uses a regular expression that recognizes alphanumeric words and internal apostrophes.
- Sentence counting is an estimate based on `.`, `!`, and `?` followed by whitespace or the end of the text. Abbreviations and unusual punctuation can affect the result.
- Keyword search counts case-insensitive literal matches, including matches inside longer strings.
- The tool processes text in memory and does not read or modify files.

## Concepts practiced

Strings, regular expressions, dictionaries, lists, loops, functions, modules, exceptions, and unit testing.

## Possible improvements

- Add a more advanced sentence tokenizer.
- Let users choose the number of frequent words.
- Add file input and exportable reports.
- Improve language-aware word tokenization.

## License

No license has been selected yet.
