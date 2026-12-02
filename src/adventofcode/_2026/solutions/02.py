from adventofcode._templates.v20231204.puzzle_to_solve import PuzzleToSolve


class Puzzle2(PuzzleToSolve):
    @property
    def day(self) -> int:
        return 2

    @property
    def year(self) -> int:
        return 2026

    @property
    def test_input(self) -> str:
        return "vvvvvv"

    @property
    def test_input_alternative(self) -> str:
        return "roygbvroygbvroygbv"

    @property
    def test_answer_a(self):
        return 35

    @property
    def test_answer_b(self):
        return 103

    def parse_input(self, input_: str) -> str:
        return input_

    @staticmethod
    def find_distance(input_: str) -> int:
        # index of each char in the pattern
        positions = [0] + ["roygbv".index(char) for char in input_]
        # compute for each char the distance to next, and 0 is 6
        return sum((b - a) % 6 or 6 for a, b in zip(positions, positions[1:]))

    @staticmethod
    def reorder(input_: str) -> str:
        return "".join(sorted(input_, key="rvbgyo".index))

    def a(self, input_: str) -> int:
        return self.find_distance(input_)

    def b(self, input_: str) -> int:
        return self.find_distance(self.reorder(input_))


puzzle = Puzzle2()
puzzle.solve()
