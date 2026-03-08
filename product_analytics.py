"""
product_analytics.py
Part A - Product Analytics Tool using Tuples and Sets
"""

from collections import namedtuple

# Define the Product named tuple
Product = namedtuple("Product", ["id", "name", "category", "price"])

# ---- Product Catalog (15 products, 4 categories) ----
p1  = Product(1,  "Laptop",            "Electronics", 75000)
p2  = Product(2,  "Smartphone",        "Electronics", 45000)
p3  = Product(3,  "Wireless Earbuds",  "Electronics", 3500)
p4  = Product(4,  "Smart Watch",       "Electronics", 12000)
p5  = Product(5,  "USB Hub",           "Electronics", 1500)
p6  = Product(6,  "T-Shirt",           "Clothing",    799)
p7  = Product(7,  "Jeans",             "Clothing",    1999)
p8  = Product(8,  "Sneakers",          "Clothing",    3499)
p9  = Product(9,  "Jacket",            "Clothing",    4999)
p10 = Product(10, "Python Crash Course","Books",      499)
p11 = Product(11, "Clean Code",        "Books",       599)
p12 = Product(12, "The Pragmatic Programmer", "Books", 649)
p13 = Product(13, "Air Fryer",         "Home",        4500)
p14 = Product(14, "LED Desk Lamp",     "Home",        999)
p15 = Product(15, "Coffee Maker",      "Home",        3200)

catalog = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15]

# ---- 5 Customer Carts (sets of Product tuples) ----
customer_1_cart = {p1, p2, p3, p10, p14}
customer_2_cart = {p2, p3, p6, p10, p13}
customer_3_cart = {p2, p3, p7, p11, p15}
customer_4_cart = {p2, p3, p8, p12, p13}
customer_5_cart = {p2, p3, p9, p10, p14}

all_carts = [customer_1_cart, customer_2_cart, customer_3_cart, customer_4_cart, customer_5_cart]

# ---- (a) Bestsellers — products in ALL carts ----
bestsellers = customer_1_cart.intersection(*all_carts[1:])
print("=== Bestsellers (in ALL carts) ===")
for p in bestsellers:
    print(f"  {p.name} ({p.category}) - ₹{p.price}")

# ---- (b) Catalog Reach — products in ANY cart ----
catalog_reach = customer_1_cart.union(*all_carts[1:])
print(f"\n=== Catalog Reach (products in any cart): {len(catalog_reach)} products ===")
for p in sorted(catalog_reach, key=lambda x: x.id):
    print(f"  {p.id}. {p.name}")

# ---- (c) Exclusive Purchases — only customer_1 bought ----
other_carts_union = customer_2_cart | customer_3_cart | customer_4_cart | customer_5_cart
exclusive = customer_1_cart - other_carts_union
print("\n=== Exclusive to Customer 1 ===")
for p in exclusive:
    print(f"  {p.name} - ₹{p.price}")


# ---- Product Recommendation Function ----
def recommend_products(customer_cart, all_carts):
    """
    Suggest products other customers bought but this customer hasn't.
    Uses set difference logic.
    """
    # union of everything other customers bought
    others = set()
    for cart in all_carts:
        if cart != customer_cart:
            others |= cart
    # recommend what others bought but this customer didn't
    recommendations = others - customer_cart
    return recommendations


print("\n=== Recommendations for Customer 1 ===")
recs = recommend_products(customer_1_cart, all_carts)
for p in sorted(recs, key=lambda x: x.id):
    print(f"  {p.name} ({p.category}) - ₹{p.price}")


# ---- Category Summary Function ----
def category_summary():
    """
    Returns a dict mapping each category to a set of product names in that category.
    Uses set comprehension.
    """
    categories = {p.category for p in catalog}
    summary = {
        cat: {p.name for p in catalog if p.category == cat}
        for cat in categories
    }
    return summary


print("\n=== Category Summary ===")
summary = category_summary()
for cat, products in sorted(summary.items()):
    print(f"  {cat}: {products}")
