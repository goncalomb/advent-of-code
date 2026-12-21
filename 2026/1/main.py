from collections import Counter
from typing import TextIO


def load(fp: TextIO):
    def gen():
        while line := fp.readline():
            yield int(line.strip())
    return list(gen())


def part1and2(data: list[int]):
    count = Counter(data).most_common()
    part1 = 1
    for i, _ in count[:3]:
        part1 *= i
    part2 = 1
    for i, _ in count[-3:]:
        part2 *= i
    return part1, part2
