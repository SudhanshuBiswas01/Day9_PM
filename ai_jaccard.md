# AI-Augmented Task — Part D

---

## Step 1 — Exact Prompt Used

> "Write a Python function that calculates the Jaccard similarity between two sets of strings. Explain what Jaccard similarity is and where it is used in industry."

---

## Step 2 — AI Output (pasted below)

**Explanation from AI:**

Jaccard similarity is a measure of how similar two sets are. It is calculated as the size of the intersection divided by the size of the union of the two sets. The value ranges from 0 (no overlap) to 1 (identical sets).

Formula:
```
Jaccard(A, B) = |A ∩ B| / |A ∪ B|
```

**Function from AI:**
```python
def jaccard_similarity(set_a, set_b):
    intersection = set_a & set_b
    union = set_a | set_b
    if not union:
        return 1.0  # both sets are empty — they are identical
    return len(intersection) / len(union)
```

---

## Step 3 — Test with Given Sets

```python
set_a = {'python', 'java', 'sql'}
set_b = {'python', 'sql', 'docker', 'aws'}

similarity = jaccard_similarity(set_a, set_b)
print(f"Jaccard Similarity: {similarity:.4f}")
```

**Output:**
```
Jaccard Similarity: 0.4000
```

**Manual Verification:**
- Intersection: {'python', 'sql'} → size = 2
- Union: {'python', 'java', 'sql', 'docker', 'aws'} → size = 5
- Jaccard = 2/5 = 0.40 ✓

---

## Analysis

**Is the formula correct?**

Yes. The AI correctly implemented `|A ∩ B| / |A ∪ B|` using Python's built-in set operators `&` and `|`. The result matches the manual calculation.

**Does it handle edge cases?**

Yes — the function handles the empty set case explicitly. If both sets are empty, their union is also empty, which would cause a division-by-zero error. The AI handles this by returning `1.0` (since two empty sets are considered identical). It does not handle the case where only one set is empty — in that case union is non-empty, so the result would naturally be `0.0`, which is correct (no overlap).

---

## Where Jaccard Similarity is Used in Industry

Jaccard similarity is widely used in recommendation systems to find users or items with similar preference profiles — for example, recommending products based on purchase history overlap between customers. In NLP, it helps compare documents or sentences by treating them as bags of words or n-grams. It is also a standard technique in plagiarism detection tools, where text passages are compared as sets of shingles (character or word n-grams). Additionally, it is used in deduplication pipelines and entity matching to identify near-duplicate records in large datasets.
