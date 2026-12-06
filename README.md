# Advent of Code: Engineering Learning Portfolio

This repository uses daily programming challenges to practice problem decomposition, core computer science patterns, Python, complexity analysis, and maintainable software design. Each day's notes connect the solution to real-world engineering and capture lessons for future work.

| Day | Title | Core Pattern | Key Data Structures | Time Complexity | Notes Link |
| --- | --- | --- | --- | --- | --- |
| 1 | ID frequency extremes | Frequency counting and ranking | pandas DataFrame and Series, frequency table | Approximately O(n + k log k) | [Notes](1/NOTES.md) |
| 2 | Circular waypoint traversal | Circular distance and sorting | List, dictionary | O(n log n) | [Notes](2/NOTES.md) |
| 3 | Counting grid squares | Coordinate geometry and pair enumeration | Set of coordinates | O(g + t²) | [Notes](3/NOTES.md) |

For Day 1, n is the number of records and k the number of distinct IDs; the estimate includes ranking the counts. For Day 2, n is the number of waypoints. For Day 3, g is the number of grid cells and t the number of marked cells. These describe the current implementations, including both parts.

## Starting a new day

Run `python new_day.py 4` from the repository root. The generator creates a new day directory with a Python starter, empty input, and a copy of the notes template. It refuses to overwrite an existing day directory. Fill in the example assertions and implementations before running the solution.
