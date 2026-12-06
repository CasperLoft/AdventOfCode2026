from pathlib import Path

file_path = Path("input3.txt")
lines = file_path.read_text().splitlines()

def decode_line(line: str):
    tree = ["#"]
    i = [idx for idx, value in enumerate(line) if value in tree]

    return i

def create_set_coords(input_list: list[str]):
    coords = set()
    for index, element in enumerate(input_list):
        indices = decode_line(element)
        for n in indices:
            coords.add((index, n))

    return coords
    # print(indices)

def part_one(line_list):
    total_squares = 0
    coordinates = create_set_coords(line_list)

    def check_for_square(base_a, base_b, length):
        return (base_a + length, base_b) in coordinates and (base_a + length,
                                                             base_b + length) in coordinates
    for a, b in coordinates:
        # Here, 'a' is the row (line number) and 'b' is the column!
        for a2, b2 in coordinates:
            if a2 == a and b2 > b:
                d = b2 - b
                if check_for_square(a, b, d):
                    total_squares += 1
    return total_squares

def part_two(line_list):
    total_squares = 0
    coordinates = create_set_coords(line_list)

    def check_for_square(base_a, base_b,base_a2, base_b2, base_dr, base_dc):
        return (base_a + base_dc, base_b - base_dr) in coordinates and (base_a2 + base_dc,
                                                             base_b2 - base_dr) in coordinates

    for a, b in coordinates:
        # Here, 'a' is the row (line number) and 'b' is the column!
        for a2, b2 in coordinates:
            dr = a2 - a
            dc = b2 - b
            if dr >= 0 and dc > 0:
                if check_for_square(a, b, a2, b2, dr, dc):
                    total_squares += 1

    return total_squares

# print(coordinates)
print("----| Day 3 - Part One |----")
print(f"Total number of squares: {part_one(lines)}\n")

print("----| Day 3 - Part Two |----")
print(f"Total number of squares: {part_two(lines)}\n")


# AI leet solution:

def count_squares(grid: list[str], allow_tilted: bool = True) -> int:
    # Store every '#' as a complex number: row + col * 1j
    trees = {
        r + c * 1j
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == "#"
    }

    total = 0
    for p1 in trees:
        for p2 in trees:
            vec = p2 - p1

            # Part 1: strictly horizontal right (real == 0, imag > 0)
            # Part 2: first quadrant edge (real >= 0, imag > 0)
            if (
            vec.real == 0 if not allow_tilted else vec.real >= 0) and vec.imag > 0:
                perp = vec * -1j  # Rotate vector 90° clockwise
                if (p1 + perp) in trees and (p2 + perp) in trees:
                    total += 1

    return total

print("----| Day 3 - AI Solution |----")
print("Part 1:", count_squares(lines, allow_tilted=False))
print("Part 2:", count_squares(lines, allow_tilted=True))

