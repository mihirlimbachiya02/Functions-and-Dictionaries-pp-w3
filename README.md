# Week 3: Functions and Dictionaries

Colab Link:- https://colab.research.google.com/drive/1RPKxCUeumvbxprg8YoWRVlDdqKrOZbCD?usp=sharing

## Programs
- `phonebook.py` - menu-driven phone book using a dictionary and functions (add, search, update, delete, exit).
- `sentence_analyzer.py` - `analyze_sentence()` returns the word count, the longest word and each word's frequency.

## Run
```
python phonebook.py
python sentence_analyzer.py
```
Or open `Week3_Functions_and_Dictionaries.ipynb` in Google Colab.

## Example (sentence analyser)
```
Enter a sentence: The quick brown fox jumps over the lazy dog. The dog barks!
Number of words: 12
Longest word: quick
Word frequency:
  the: 3
  quick: 1
  ...
  dog: 2
```

## Design notes
- Names are normalised with `.strip().title()` so searches ignore case.
- Phone numbers must be exactly 10 digits and are stored as text.
- Duplicate contacts are rejected; use Update to change a number.
- Punctuation is ignored in the sentence analyser; ties for longest word return the first one.
