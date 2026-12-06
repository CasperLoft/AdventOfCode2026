from pathlib import Path


def part_one(lines: list[str]):
    raise NotImplementedError("TODO: implement part one")


def part_two(lines: list[str]):
    raise NotImplementedError("TODO: implement part two")


if __name__ == "__main__":
    # TODO: Replace these placeholders with the puzzle's example and expected answers.
    # example_lines = ["example input"]
    # assert part_one(example_lines) == expected_part_one
    # assert part_two(example_lines) == expected_part_two

    lines = Path(__file__).with_name("input4.txt").read_text(encoding="utf-8").splitlines()
    print("Part one:", part_one(lines))
    print("Part two:", part_two(lines))
