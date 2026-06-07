def build_bad_character_table(pattern):
    # Stores the last position of each character in the pattern.
    table = {}
    for index in range(len(pattern)):
        table[pattern[index]] = index
    return table


def build_good_suffix_table(pattern):
    # This table tells how far to shift when a suffix has already matched.
    length = len(pattern)
    shift = [0] * (length + 1)
    border = [0] * (length + 1)

    i = length
    j = length + 1
    border[i] = j

    while i > 0:
        while j <= length and pattern[i - 1] != pattern[j - 1]:
            if shift[j] == 0:
                shift[j] = j - i
            j = border[j]
        i -= 1
        j -= 1
        border[i] = j

    j = border[0]
    for i in range(length + 1):
        if shift[i] == 0:
            shift[i] = j
        if i == j:
            j = border[j]

    return shift


def boyer_moore_search(text, pattern):
    if pattern == "":
        return []

    bad_character = build_bad_character_table(pattern)
    good_suffix = build_good_suffix_table(pattern)
    matches = []
    comparisons = 0

    text_length = len(text)
    pattern_length = len(pattern)
    start = 0

    while start <= text_length - pattern_length:
        j = pattern_length - 1

        while j >= 0 and pattern[j] == text[start + j]:
            comparisons += 1
            j -= 1

        if j < 0:
            matches.append(start)
            print("Pattern found at index", start)
            start += good_suffix[0]
        else:
            comparisons += 1
            mismatched_char = text[start + j]
            last_position = bad_character.get(mismatched_char, -1)
            bad_shift = max(1, j - last_position)
            suffix_shift = good_suffix[j + 1]
            start += max(bad_shift, suffix_shift)

    print("Total comparisons:", comparisons)
    return matches


def run_examples():
    examples = [
        ("ABAAABCD", "ABC"),
        ("ABAAABAACD", "ABA"),
        ("AAAAAAAAAAAAAAA", "AAAAAB"),
        ("THE QUICK BROWN FOX JUMPS OVER THE QUICK DOG", "QUICK"),
    ]

    for text, pattern in examples:
        print("Text:", text)
        print("Pattern:", pattern)
        result = boyer_moore_search(text, pattern)
        print("Match positions:", result)
        print("-" * 40)


if __name__ == "__main__":
    run_examples()
