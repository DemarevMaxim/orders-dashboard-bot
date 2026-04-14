import json

with open("mock_orders.json", "r", encoding="utf-8") as f:
    orders = json.load(f)

fixed_orders = []

for order in orders:

    items = []

    for item in order.get("items", []):
        items.append({
            "productName": item["productName"],
            "quantity": item["quantity"],
            "initialPrice": item["initialPrice"]
        })

    fixed_order = {
        "firstName": order["firstName"],
        "lastName": order["lastName"],
        "phone": order["phone"],
        "email": order["email"],
        "items": items
    }

    fixed_orders.append(fixed_order)

with open("mock_orders_fixed.json", "w", encoding="utf-8") as f:
    json.dump(fixed_orders, f, ensure_ascii=False, indent=2)

print("Файл исправлен: mock_orders_fixed.json")
