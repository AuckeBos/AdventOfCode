from collections import Counter
from math import prod
from typing import Iterator

from adventofcode._templates.v20231204.puzzle_to_solve import PuzzleToSolve


class Puzzle1(PuzzleToSolve):
    @property
    def day(self) -> int:
        return 1

    @property
    def year(self) -> int:
        return 2026

    @property
    def test_input(self) -> str:
        return """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

    @property
    def test_answer_a(self) -> int:
        return 186276

    @property
    def test_answer_b(self) -> int:
        return 193050

    def parse_input(self, input_: str) -> Iterator[int]:
        return (int(x) for x in input_.splitlines())

    def a(self, input_: Iterator[int]):
        return prod(key for key, _ in Counter(input_).most_common(3))

    def b(self, input_: Iterator[int]):
        return prod(key for key, _ in Counter(input_).most_common()[:-4:-1])


puzzle = Puzzle1()
puzzle.solve()
