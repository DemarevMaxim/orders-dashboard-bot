import json
import requests

DOMAIN = "https://maximdemarev.retailcrm.ru"
API_KEY = "RYpmEvaUG0847ycE4j0UcRdz7a2KwBpg"

API_URL = f"{DOMAIN}/api/v5/orders/create?apiKey={API_KEY}"

with open("mock_orders.json", "r", encoding="utf-8") as file:
    orders = json.load(file)

success = 0
errors = 0

for order in orders:

    payload = {
        "firstName": order["firstName"],
        "lastName": order["lastName"],
        "phone": order["phone"],
        "email": order["email"],
        "items": order["items"]
    }
    
    print(json.dumps({"order": payload}, indent=2, ensure_ascii=False))

    response = requests.post(
        API_URL,
        data={
            "order": json.dumps(payload, ensure_ascii=False)
        },
        headers={
            "Content-Type": "application/x-www-form-urlencoded"
        }
    )
    result = response.json()

    if result.get("success"):
        success += 1
        print("Создан заказ:", result)
    else:
        errors += 1
        print("Ошибка:", result)

print("Успешно:", success)
print("Ошибки:", errors)

