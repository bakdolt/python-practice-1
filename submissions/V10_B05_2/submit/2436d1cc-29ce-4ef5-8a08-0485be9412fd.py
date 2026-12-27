from math import hypot


def query_similarity(left: list[int], right: list[int]) -> float | None:
    if len(left) != len(right):
        return None
    scale = hypot(*left) * hypot(*right)
    if not scale:
        return None
    dot = sum(x * y for x, y in zip(left, right))
    return round(dot / scale, 4)