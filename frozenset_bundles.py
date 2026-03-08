"""
frozenset_bundles.py
Part B - Bundle Discount System using frozenset
"""

"""
=== What is frozenset? ===
A frozenset is an immutable version of a Python set.
Once created, you cannot add or remove elements from it.

set vs frozenset:
  - set       : mutable, cannot be used as a dictionary key or inside another set
  - frozenset : immutable, hashable, can be used as a dictionary key

When to use frozenset in real systems:
  - When you need to use a set as a dictionary key (like bundle combos)
  - When you want to protect a set from accidental modification
  - In caching/memoization where keys must be hashable
  - In graph algorithms where node groups need to be unique and hashable
"""

import timeit

# ---- Bundle Discount Dictionary ----
# Keys are frozensets of category combinations, values are discount %
bundle_discounts = {
    frozenset({"Electronics", "Books"}):    10,
    frozenset({"Clothing", "Home"}):        15,
    frozenset({"Electronics", "Home"}):     8,
    frozenset({"Books", "Clothing"}):       5,
    frozenset({"Electronics", "Clothing", "Books"}): 20,
}

print("=== Available Bundle Discounts ===")
for bundle, discount in bundle_discounts.items():
    print(f"  {set(bundle)}  -->  {discount}% off")


# ---- Bundle Checker Function ----
def check_bundle_discount(cart):
    """
    Checks if the cart's categories match any bundle deal.
    Returns the highest applicable discount.
    """
    # get categories present in this cart
    cart_categories = frozenset(p.category for p in cart)

    best_discount = 0
    matched_bundle = None

    for bundle, discount in bundle_discounts.items():
        # check if all categories in the bundle are present in the cart
        if bundle.issubset(cart_categories):
            if discount > best_discount:
                best_discount = discount
                matched_bundle = bundle

    if best_discount > 0:
        return {
            "discount": best_discount,
            "bundle": set(matched_bundle),
            "cart_categories": set(cart_categories)
        }
    else:
        return {"discount": 0, "bundle": None, "cart_categories": set(cart_categories)}


# Test with sample carts
from collections import namedtuple
Product = namedtuple("Product", ["id", "name", "category", "price"])

test_cart_1 = {
    Product(1, "Laptop", "Electronics", 75000),
    Product(10, "Python Crash Course", "Books", 499),
    Product(6, "T-Shirt", "Clothing", 799),
}

test_cart_2 = {
    Product(13, "Air Fryer", "Home", 4500),
    Product(7, "Jeans", "Clothing", 1999),
}

test_cart_3 = {
    Product(2, "Smartphone", "Electronics", 45000),
}

print("\n=== Bundle Discount Checker ===")
for i, cart in enumerate([test_cart_1, test_cart_2, test_cart_3], 1):
    result = check_bundle_discount(cart)
    print(f"\n  Cart {i} categories: {result['cart_categories']}")
    if result["discount"] > 0:
        print(f"  Matched bundle: {result['bundle']}")
        print(f"  Discount Applied: {result['discount']}%")
    else:
        print(f"  No bundle discount available.")


# ---- Performance Benchmark: set vs frozenset ----
iterations = 100000

set_time = timeit.timeit(
    stmt="s = set({'Electronics', 'Books', 'Clothing', 'Home'})",
    number=iterations
)

frozenset_time = timeit.timeit(
    stmt="fs = frozenset({'Electronics', 'Books', 'Clothing', 'Home'})",
    number=iterations
)

print(f"\n=== Performance Benchmark ({iterations} iterations) ===")
print(f"  set creation time      : {set_time:.4f} seconds")
print(f"  frozenset creation time: {frozenset_time:.4f} seconds")

"""
Benchmark results (approximate, may vary by machine):
  set creation time      : ~0.08 seconds
  frozenset creation time: ~0.09 seconds

Conclusion:
  frozenset is marginally slower to create than set because of the hashing step.
  However, frozenset lookup as a dict key is O(1) just like any hashable type.
  The performance difference is negligible for most applications.
  Use frozenset when immutability and hashability matter more than creation speed.
"""
