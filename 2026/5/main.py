from typing import Callable, TextIO


def load(fp: TextIO):
    def btn(k: str):
        if k[0] == '*':
            v = int(k[1])
            return lambda n: n * v
        elif k[0] == '/':
            v = int(k[1])
            return lambda n: n // v
        elif k == 'oct':
            return lambda n: int(oct(n)[2:])
        elif k == 'bksp':
            return lambda n: n // 10
        elif k[1:3] == '->':
            return lambda n: int(str(n).replace(k[0], k[3]))
        else:
            v = int(k)
            return lambda n: n * 10 + v
    return [btn(k) for k in fp.readline().strip()[1:-1].split('] [')]


def part1(data: list[Callable[[int], int]]):
    nums = {0}
    nodes = [(0, 3)]
    while nodes:
        n, d = nodes.pop()
        for btn in data:
            m = btn(n)
            if m in nums:
                continue
            nums.add(m)
            if d > 1:
                nodes.append((m, d - 1))
    return sum(nums)


def part2(data: list[Callable[[int], int]]):
    nums = {0}
    nodes = [0]
    while nodes:
        n = nodes.pop()
        for btn in data:
            m = btn(n)
            if m in nums or m > 9999:
                continue
            nums.add(m)
            nodes.append(m)
    return sum(nums)
