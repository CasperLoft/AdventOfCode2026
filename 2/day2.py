from pathlib import Path
from itertools import pairwise

file_path = Path("input2.txt")
robot_program = file_path.read_text()

WAYPOINT_SEQUENCE = "roygbv"
TRACK_SIZE = len(WAYPOINT_SEQUENCE)
TO_IDX = {ch: i for i, ch in enumerate(WAYPOINT_SEQUENCE)}

positions = [TO_IDX[ch] for ch in robot_program]
# print(positions)

def calculate_distance(list):
    current_position = 0
    total_distance = 0

    for n in list:
        if n == current_position:
            total_distance += 6
        elif n > current_position:
            total_distance += n - current_position
        elif n < current_position:
            total_distance += 6 - current_position + n

        current_position = n
        # print(f"Distance so far: {total_distance}")

    print(f"Total distance: {total_distance}")

print("----| Day 2 - Part One |----")
calculate_distance(positions)

# Part Two

sorted_positions = sorted(positions, key=lambda x: (x != 0, -x))

print("----| Day 2 - Part Two |----")
calculate_distance(sorted_positions)

# --- Pure AI solution ---
def calculate_distance_AI(waypoints: list[int]) -> int:
    return sum((b - a) % TRACK_SIZE or TRACK_SIZE for a, b in pairwise([0, *waypoints]))

print("\n--- Part One with AI ---")
print(f"Total distance: {calculate_distance_AI(positions)}")

print("--- Part Two with AI ---")
print(f"Total distance: {calculate_distance_AI(sorted_positions)}")
