# Interview Answers — Part C

---

## Q1 — Tuple Immutability (Conceptual)

**Code in question:**
```python
t = ([1, 2], [3, 4])
t[0][0] = 99
```

**Answer:**

This code **works** — it does not raise an error.

The result is `t = ([99, 2], [3, 4])`.

**Why it works:**

A tuple is immutable, which means you cannot reassign its elements — you cannot do `t[0] = something_else`. But `t[0]` here is a list, and lists are mutable. So we're not changing the tuple itself; we're modifying an object that the tuple holds a reference to.

The tuple still points to the same two list objects — those references didn't change. But the content inside the list changed, which is perfectly allowed.

**What this reveals about tuple immutability:**

Tuple immutability is about the references (pointers) being fixed, not the actual content of the objects being referenced. If a tuple contains mutable objects like lists, those inner objects can still be changed. This is a classic Python gotcha — tuples are only "shallow immutable."

---

## Q2 — Duplicate Detection (Coding)

**Function:**
```python
def find_duplicates(lst):
    seen = set()
    duplicates = set()
    for item in lst:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return duplicates
```

**How it works:**

We use two sets: `seen` tracks elements we've come across, and `duplicates` collects elements we've seen more than once. Each element is checked in O(1) time, so the overall complexity is **O(n)**.

No Counter, no nested loops — just set operations.

**Example:**
```
find_duplicates([1, 2, 3, 2, 4, 3, 5])
# Output: {2, 3}
```

---

## Q3 — Debug Problem

**Buggy code:**
```python
def unique_to_each(a, b):
    result = set(a) - set(b)
    return list(result)
```

**Test:**
```
unique_to_each([1, 2, 3], [3, 4, 5])
# Expected: [1, 2, 4, 5]
# Actual:   [1, 2]
```

**Why it gives the wrong result:**

`set(a) - set(b)` only gives elements that are in `a` but **not** in `b`. It completely ignores elements that are in `b` but not in `a` (which is 4 and 5). So we only get `{1, 2}` instead of `{1, 2, 4, 5}`.

The correct operation is the **symmetric difference** (`^`), which gives elements that are in either set but not in both.

**Fixed function:**
```python
def unique_to_each(a, b):
    result = set(a) ^ set(b)   # symmetric difference
    return list(result)
```

**Verification:**
```
unique_to_each([1, 2, 3], [3, 4, 5])
# Output: [1, 2, 4, 5]  ✓
```
