import json
from triage import extract

misses = []
count = 0

with open("dataset.json") as f:
    dataset = json.load(f)

for item in dataset:
    review = extract(item["review"])
    if review.category == item["expected"] :
        count = count+1
    else:
        missed = {"review":item["review"], "category": review.category, "expected": item["expected"]}
        misses.append(missed)

print(f"accuracy: {(count/len(dataset))*100:.1f}%")
print("misses:")
for r in misses:
    print(f"review: {r['review']} | expected: {r['expected']} | model: {r['category']}")
