from typing import TextIO


def load(fp: TextIO):
    return [line.strip() for line in fp.readlines()]


def part1(data: list[str]):
    w, h = len(data[0]), len(data)
    count = 0
    for y0 in range(h):
        for x0 in range(w):
            if data[y0][x0] == '#':
                for x1 in range(x0 + 1, w):
                    if data[y0][x1] == '#':
                        y1 = y0 + x1 - x0
                        if y1 < h and data[y1][x0] == data[y1][x1] == '#':
                            count += 1
    return count


def part2(data: list[str]):
    w, h = len(data[0]), len(data)
    count = 0
    for y0 in range(h):
        for x0 in range(w):
            if data[y0][x0] == "#":
                for y1 in range(y0, min(y0 + x0 + 1, h)):
                    for x1 in range(x0 + 1, w):
                        if data[y1][x1] == '#':
                            dx, dy = x1 - x0, y1 - y0
                            x2, y2 = x1 - dy, y1 + dx
                            x3, y3 = x0 - dy, y0 + dx
                            if y2 < h and data[y2][x2] == data[y3][x3] == '#':
                                count += 1
    return count
