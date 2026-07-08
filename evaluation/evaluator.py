import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import json
from src.retriever import retrieve

with open("evaluation/benchmark.json", "r", encoding="utf-8") as f:
    benchmark = json.load(f)

print("=" * 80)
print("RAG Evaluation")
print("=" * 80)

for test in benchmark:

    print("\n" + "=" * 80)
    print(f"Question          : {test['question']}")
    print(f"Expected Pages    : {test['expected_pages']}")
    results = retrieve(test["question"])

    retrieved_pages = []

    for score, result in results[:5]:
        page = result.payload["page"]
        retrieved_pages.append(page)

    test["retrieved_pages"] = retrieved_pages

    print(f"Retrieved Pages   : {retrieved_pages}")
    correct = len(
        set(test["expected_pages"]).intersection(set(retrieved_pages))
    )

    if test["expected_pages"]:
        recall = correct / len(test["expected_pages"])
        print(f"Recall@5         : {recall:.2f}")

    if not test["expected_pages"]:
        print("Status            : Ground Truth Missing")

    elif set(test["expected_pages"]).issubset(set(retrieved_pages)):
        print("Status            : PASS ✅")

    else:
        print("Status            : FAIL ❌")
        
with open("evaluation/benchmark.json", "w", encoding="utf-8") as f:
    json.dump(benchmark, f, indent=4, ensure_ascii=False)

print("\nBenchmark Updated Successfully ✅")        