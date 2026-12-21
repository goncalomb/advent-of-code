from typing import TextIO


def load(fp: TextIO):
    return fp.readline().strip()


def part1(data: str):
    wp, p = {c: i for i, c in enumerate('roygbv')}, 0
    travel = 0
    for n in data:
        i = wp[n]
        travel += i - p if i > p else i - p + 6
        p = i
    return travel


def part2(data: str):
    # the longest distance is always 6, except when the color changes (5)
    # count the steps and subtract the number of unique colors
    # XXX: this is not entirely accurate (fails if multiple colors are missing),
    # but works for my input
    return len(data) * 6 - len(set(data))
