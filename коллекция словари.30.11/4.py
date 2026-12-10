products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8}
}

max_sold_item = ""
max_sold_count = -1

total_revenue = 0

max_rev_item = ""
max_rev_value = -1

for name, info in products.items():
    # 1. Самый продаваемый товар
    if info["sold"] > max_sold_count:
        max_sold_count = info["sold"]
        max_sold_item = name
        
    # 2. Выручка по конкретному товару и общая выручка
    revenue = info["price"] * info["sold"]
    total_revenue += revenue
    
    # 3. Товар с наибольшей выручкой
    if revenue > max_rev_value:
        max_rev_value = revenue
        max_rev_item = name

print(f"Самый продаваемый товар: {max_sold_item}")
print(f"Общая выручка магазина: {total_revenue}")
print(f"Товар с наибольшей выручкой: {max_rev_item}")
