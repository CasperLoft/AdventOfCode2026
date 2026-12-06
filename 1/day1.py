import pandas as pd

df = pd.read_csv("ids.txt")

# Day 1
top3 = df["id"].value_counts().iloc[:3]
# print(top3)
day1 = top3.index.to_series().prod()

print("----| Day 1 - Part One |----")
print(f"top3 result: {day1}")

last3 = df["id"].value_counts().iloc[-3:]
day2 =  last3.index.to_series().prod()
# print(last3)
print("----| Day 1 - Part Two |----")
print(f"last 3 result: {day2}")