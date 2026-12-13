import re


def analyze_sentence(sentence):
    """Return (word_count, longest_word, frequency_dict) for a sentence.

    Words are lower-cased and punctuation is ignored, so 'The' and 'the,'
    count as the same word. If two words tie for longest, the first wins.
    """
    words = re.findall(r"[a-z0-9']+", sentence.lower())
    if not words:
        return 0, "", {}
    longest = max(words, key=len)
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return len(words), longest, frequency


def main():
    sentence = input("Enter a sentence: ")
    count, longest, frequency = analyze_sentence(sentence)
    if count == 0:
        print("No words found.")
        return
    print(f"Number of words: {count}")
    print(f"Longest word: {longest}")
    print("Word frequency:")
    for word, times in frequency.items():
        print(f"  {word}: {times}")


if __name__ == "__main__":
    main()
