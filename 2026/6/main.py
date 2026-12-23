from typing import TextIO


def load(fp: TextIO):
    def gen():
        while line := fp.readline():
            d = line.find('-')
            yield int(line[:d]), [int(n) for n in line[d+1:].split(',')]
    return dict(gen())


def build_connections(data: dict[int, list[int]]):
    r = {}
    for k, v in data.items():
        for n in v:
            if n in r:
                r[n].append(k)
            else:
                r[n] = [k]
            if k in r:
                r[k].append(n)
            else:
                r[k] = [n]
    return r


def part1and2(data: str):
    # XXX: fail
    # conn = build_connections(data)
    # print(conn)
    return -1, -1


# def part1(data: dict[int, list[int]]):
#     return len(data)


# def part2(data: dict[int, list[int]]):
#     return len(data)
