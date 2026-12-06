# Day 3: Counting grid squares

## 1. The Problem Pattern (Core CS Concepts)

Represent each marked grid cell as a coordinate in a set. Examine ordered pairs of marked points as candidate square edges, then check whether the other two corners exist. Part one restricts edges to horizontal ones; part two also accepts tilted squares using a perpendicular vector.

## 2. Real-World Software Engineering Application

Spatial indexing and coordinate transforms appear in image analysis, map features, collision detection, and geometric validation. Hash-based membership checks make it practical to verify candidate shapes against a sparse collection of points.

## 3. Complexity & Bottlenecks (Big-O Analysis)

Let g be the number of grid cells and t the number of marked cells. Building the coordinate set scans the grid in O(g) time; enumerating pairs costs O(t²), with expected O(1) set membership checks per pair. Overall time is O(g + t²), and additional space is O(t), excluding the input grid. Both parts rebuild the set; the quadratic pair enumeration dominates for many marked cells.

## 4. Bugs & Mental Friction

- TODO: Record bugs, surprises, and what you found difficult.

## 5. Python Idioms & Tricks Used

- `enumerate` captures row and column indices, and a set of tuples provides fast coordinate membership tests.
- Nested functions share the surrounding coordinate set when checking candidate corners.
- The alternative solution uses a set comprehension and complex numbers to represent points; multiplication by `-1j` rotates an edge by 90 degrees.
- `splitlines()` converts the input text into grid rows.

## 6. Clean Refactor Notes

- TODO: Record improvements you would make and why.

## 7. Rabbit Holes to Explore Further

- TODO: List questions and topics to investigate.
