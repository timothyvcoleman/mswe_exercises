# Using Python+numpy, or any other array programming language, implement a program that takes as input an array of
# characters (the characters from Pride and Prejudice, for example), normalizes to UPPERCASE, ignores words smaller
# than 2 characters, and replaces characters with their Leet  counterparts when there is a one-to-one mapping. Then it
# prints out the 5 most frequently occurring 2-grams. (2-grams are all 2 consecutive words in a sequence) Note that you
# should stick to the array programming style as much as possible. This means: avoid explicit iteration over the
# elements of the array. If you find yourself writing an iteration, think of how you could do it with one or more array 
# operations. (Sometimes, it's not possible; but most often it is)

import re, string, sys
import numpy as np

def main():
    words = []

    file_path = sys.argv[1]

    with open(file_path, "r", encoding="utf-8") as contents:
        text = contents.read()
        normalized = text.upper()
        words = re.sub(r"[^A-Z]+", " ", normalized).strip().split()
        raw = np.frombuffer(" ".join(words).encode("ascii"), dtype=np.uint8).copy()
        table = np.arange(256, dtype=np.uint8)
        table[np.array(
            # leet equivalents for X, H, C, etc not provided to preserve visual semblance of intial word
            [ord("A"), ord("E"), ord("I"), ord("O"), ord("L"), ord("S"), ord("T"), ord("B"), ord("G"), ord("Z"), ord("Q"), ord("P")], dtype=np.uint8)] = np.array(
            [ord("4"), ord("3"), ord("!"), ord("0"), ord("1"), ord("$"), ord("7"), ord("8"), ord("6"), ord("2"), ord("9"), ord("?")], dtype=np.uint8
        )

        leet_bytes = table[raw]
        leet_words = leet_bytes.tobytes().decode("ascii").split(" ")

        words_arr = np.array(leet_words, dtype=str)

        keep_mask = np.char.str_len(words_arr) > 1
        filtered_words = words_arr[keep_mask]

        bigrams_1d = np.char.add(np.char.add(filtered_words[:-1], " "), filtered_words[1:])

        uniq_bigrams, counts = np.unique(bigrams_1d, return_counts=True)
        sorted_bigrams = sorted(zip(uniq_bigrams, counts), key=lambda x: x[1], reverse=True)

        for w, c in sorted_bigrams[:5]:
            print(w, '-', c)
            
if __name__ == "__main__":
    main()