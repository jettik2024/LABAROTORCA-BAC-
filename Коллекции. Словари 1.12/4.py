products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8}
}

best_selling_product = ""
max_sold = -1

total_revenue = 0

top_revenue_product = ""
max_revenue = -1

for name, info in products.items():
    # 1. Ищем самый продаваемый товар
    if info["sold"] > max_sold:
        max_sold = info["sold"]
        best_selling_product = name
        
    # 2. Считаем выручку по текущему товару и прибавляем к общей
    revenue = info["price"] * info["sold"]
    total_revenue += revenue
    
    # 3. Ищем товар с наибольшей выручкой
    if revenue > max_revenue:
        max_revenue = revenue
        top_revenue_product = name

print(f"Самый продаваемый товар: {best_selling_product}")
print(f"Общая выручка магазина: {total_revenue}")
print(f"Товар с наибольшей выручкой: {top_revenue_product}")
