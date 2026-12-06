# Day 1: ID frequency extremes

## 1. The Problem Pattern (Core CS Concepts)

Count occurrences of each ID, rank the distinct IDs by frequency, and multiply the three most frequent IDs for part one and the three least frequent for part two. This combines frequency aggregation with ranking and reduction.

## 2. Real-World Software Engineering Application

Frequency tables help identify popular products, frequent error codes, or uncommon events. Ranking the counts can surface both the busiest and least-used categories for investigation.

## 3. Complexity & Bottlenecks (Big-O Analysis)

Let n be the number of rows and k the number of distinct IDs. Counting is approximately O(n), and sorting the k counts is O(k log k), giving O(n + k log k) time. The loaded DataFrame and frequency table use O(n + k) space. The script computes `value_counts()` twice, repeating that work. Ties follow pandas' ordering behavior; the code does not define a separate tie-break rule.

## 4. Bugs & Mental Friction

- TODO: Record bugs, surprises, and what you found difficult.

## 5. Python Idioms & Tricks Used

- `pandas.read_csv` loads tabular data, and `value_counts()` counts and orders values.
- `.iloc[:3]` and `.iloc[-3:]` select the ends of the ranked counts.
- `.index.to_series().prod()` multiplies the selected ID values rather than their frequencies.
- F-strings format the output.

## 6. Clean Refactor Notes

- TODO: Record improvements you would make and why.

## 7. Rabbit Holes to Explore Further

- TODO: Explore frequency tables and how `value_counts()` relates IDs in the index to their counts; compare it with Python's `Counter`.
  - Read [pandas `value_counts`](https://pandas.pydata.org/docs/reference/api/pandas.Series.value_counts.html) and [Python's `Counter`](https://docs.python.org/3/library/collections.html#collections.Counter).
- TODO: Investigate ranking and tie handling when several IDs have the same frequency, especially at the top-three or bottom-three boundary.
  - Start with the sorting behavior in [pandas `value_counts`](https://pandas.pydata.org/docs/reference/api/pandas.Series.value_counts.html).
