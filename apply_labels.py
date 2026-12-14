import json

labels = [
    "bug", "other", "bug", "feature_request", "feature_request",
    "other", "bug", "bug", "bug", "bug",
    "bug", "other", "feature_request", "bug", "praise",
    "bug", "praise", "praise", "praise",
]

with open("dataset.json") as f:
    dataset = json.load(f)

assert len(dataset) == len(labels), "Label count does not match dataset"

for item, label in zip(dataset, labels):
    item["expected"] = label

with open("dataset.json", "w") as f:
    json.dump(dataset, f, indent=2, ensure_ascii=False)

print("Labels applied")