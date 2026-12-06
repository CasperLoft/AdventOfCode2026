#!/usr/bin/env python3
"""Create a starter directory for a new day without overwriting existing work."""

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def positive_day(value: str) -> int:
    try:
        day = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("day must be a positive integer") from exc
    if day < 1:
        raise argparse.ArgumentTypeError("day must be a positive integer")
    return day


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", type=positive_day, help="positive day number")
    day = parser.parse_args().day

    template = (ROOT / "templates" / "NOTES_TEMPLATE.md").read_text(encoding="utf-8")
    directory = ROOT / str(day)
    try:
        directory.mkdir()
    except FileExistsError:
        parser.error(f"{directory} already exists; no files were changed")

    starter = '''from pathlib import Path


def part_one(lines: list[str]):
    raise NotImplementedError("TODO: implement part one")


def part_two(lines: list[str]):
    raise NotImplementedError("TODO: implement part two")


if __name__ == "__main__":
    # TODO: Replace these placeholders with the puzzle's example and expected answers.
    # example_lines = ["example input"]
    # assert part_one(example_lines) == expected_part_one
    # assert part_two(example_lines) == expected_part_two

    lines = Path(__file__).with_name("inputDAY.txt").read_text(encoding="utf-8").splitlines()
    print("Part one:", part_one(lines))
    print("Part two:", part_two(lines))
'''.replace("inputDAY.txt", f"input{day}.txt")
    (directory / f"day{day}.py").write_text(starter, encoding="utf-8")
    (directory / f"input{day}.txt").touch(exist_ok=False)
    (directory / "NOTES.md").write_text(template, encoding="utf-8")
    print(f"Created {directory}")


if __name__ == "__main__":
    main()
