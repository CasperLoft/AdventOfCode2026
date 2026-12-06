# Day 2: Circular waypoint traversal

## 1. The Problem Pattern (Core CS Concepts)

Map colors to positions on a six-position circular track and sum forward distances from the starting position through the program. Returning to the same position costs a full lap. Part two sorts the positions before traversing them, using a custom ordering.

## 2. Real-World Software Engineering Application

Circular distance is useful for ring buffers, clock arithmetic, rotating machinery, and cyclic schedulers. Mapping external labels to numeric positions separates input representation from the traversal calculation.

## 3. Complexity & Bottlenecks (Big-O Analysis)

For n waypoints, mapping and either distance calculation take O(n) time and O(n) space for the positions. Sorting for part two takes O(n log n) time and O(n) auxiliary space in the general case. The AI alternative constructs a list containing the starting point and all waypoints, also using O(n) additional space.

## 4. Bugs & Mental Friction

- TODO: Record bugs, surprises, and what you found difficult.

## 5. Python Idioms & Tricks Used

- `Path.read_text()` loads the program, while a dictionary comprehension maps waypoint characters to indices.
- A tuple sort key, `(x != 0, -x)`, places zero first and other positions in descending order.
- `itertools.pairwise` iterates over consecutive positions; `[0, *waypoints]` prepends the starting point.
- `(b - a) % TRACK_SIZE or TRACK_SIZE` converts a zero remainder into one full lap.

## 6. Clean Refactor Notes

- TODO: Record improvements you would make and why.

## 7. Rabbit Holes to Explore Further

- TODO: List questions and topics to investigate.
