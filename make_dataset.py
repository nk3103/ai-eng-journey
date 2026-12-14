import json

from datasets import load_dataset

ds = load_dataset("sealuzh/app_reviews", split="train")
pool = ds.shuffle(seed=22).select(range(5000))


def pick(low, high, count):
    rows = [
        r for r in pool
        if low <= r["star"] <= high and 40 <= len(r["review"]) <= 400
    ]
    return rows[:count]


# Skew toward low ratings, where bugs and requests live
chosen = pick(1, 2, 10) + pick(3, 3, 5) + pick(4, 5, 5)

dataset = [
    {"review": r["review"], "star": r["star"], "expected": ""}
    for r in chosen
]

with open("dataset.json", "w") as f:
    json.dump(dataset, f, indent=2, ensure_ascii=False)

print(f"Wrote {len(dataset)} reviews to dataset.json")