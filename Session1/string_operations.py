def first_unique_index(text):
    for i in range(len(text)):
        if text.count(text[i]) == 1:
            return i
    return -1


def count_vowels(test):
    vowels=['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
    count=0
    for text in test:
        if text in vowels:
            count += 1
    return count


def count_vowels(test):
    vowels=['a', 'e', 'i', 'o', 'u']
    count=0
    test=test.lower()
    for text in test:
        if text in vowels:
            count += 1
    return count
