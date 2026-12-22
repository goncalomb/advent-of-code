from typing import TextIO


def load(fp: TextIO):
    return [line.strip() for line in fp.readlines()]


def is_valid_cut(bc: str, sz: int):
    for i in range(len(bc)):
        if len(set(bc[i::sz]) - {'?'}) > 1:
            return False
    return True


def find_min_cut(bc: str):
    for sz in range(1, len(bc)):
        if is_valid_cut(bc, sz):
            return sz
    return len(bc)


def part1(data: list[str]):
    count = 0
    for bc in data:
        count += find_min_cut(bc)
    return count


def part2(data: list[str]):
    return find_min_cut(''.join(data))
