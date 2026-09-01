import collections


def add_odds(start: int, end: int) -> int:
    return sum(x for x in range(start, end+1) if x % 2 != 0)


def add_evens(start: int, end: int) -> int:
    return sum(x for x in range(start, end+1) if x % 2 == 0)


def add_squares(*bases: int) -> int:
    return sum(x**2 for x in bases)


def split_str(seq: str, *bounds: int)->None:
    a, b, c, d = bounds
    print(seq[a:b+1], seq[c:d+1])


def get_even_lines(file_path: str) -> None:
    with open(file_path, 'r') as f:
        # print("\n".join([line.rstrip() for i, line in enumerate(f, start=1) if i % 2 == 0]))
        print(''.join(f.readlines()[1::2]))


def count_char_occurrence(text: str, chars: list[str]) -> None:
    count = collections.Counter(text)
    print(' '.join([str(count[char]) for char in chars]))


def count_words_occurrence(text: str) -> None:
    #count = collections.Counter(text.split())
    #print('\n'.join([f'{word} {count[word]}' for word in collections.Counter(text.split())]))
    for key, value in collections.Counter(text.split()).items():
        print(key, value)