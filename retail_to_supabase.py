import requests
import json

# --- RetailCRM ---
RETAIL_DOMAIN = "https://maximdemarev.retailcrm.ru"
RETAIL_API_KEY = "RYpmEvaUG0847ycE4j0UcRdz7a2KwBpg"

RETAIL_URL = f"{RETAIL_DOMAIN}/api/v5/orders"

# --- Supabase ---
SUPABASE_URL = "https://qiefiiynjrbgyzpwnrcm.supabase.co"
SUPABASE_KEY = "sb_publishable_eHgdfHV6SMQQ-4cLxDiYpA_HTdS-4Cp"

SUPABASE_TABLE_URL = f"{SUPABASE_URL}/rest/v1/orders"

headers_supabase = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json",
    "Prefer": "return=representation"
}

params = {
    "apiKey": RETAIL_API_KEY,
    "limit": 50,
    "page": 1
}

response = requests.get(RETAIL_URL, params=params)

data = response.json()

print("RETAIL RESPONSE:", data)

orders = data.get("orders", [])

success = 0
errors = 0

for order in orders:
    payload = {
        "order_id": order.get("id"),
        "first_name": order.get("firstName"),
        "last_name": order.get("lastName"),
        "phone": order.get("phone"),
        "email": order.get("email"),
        "total_sum": order.get("totalSumm"),
        "created_at": order.get("createdAt")
    }

    r = requests.post(
        SUPABASE_TABLE_URL,
        headers=headers_supabase,
        json=payload
    )

    if r.status_code in [200, 201]:
        success += 1
        print("Добавлен заказ:", payload["order_id"])
    else:
        errors += 1
        print("Ошибка:", r.text)

print("Успешно:", success)
print("Ошибки:", errors)

