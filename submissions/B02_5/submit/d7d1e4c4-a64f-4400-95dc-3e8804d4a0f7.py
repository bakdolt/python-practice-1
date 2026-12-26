from collections import Counter


def distinct_frequencies(codes: list[int]) -> bool:
    frequencies = Counter(codes)
    return len(set(frequencies.values())) == len(frequencies)
