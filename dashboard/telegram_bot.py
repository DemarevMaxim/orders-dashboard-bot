import requests
import time

# --- Telegram ---
BOT_TOKEN = "8175790265:AAEd8cFkpc25vhL_t4WshdiPYGRi4g-3HBY"

# --- Supabase ---
SUPABASE_URL = "https://qiefiiynjrbgyzpwnrcm.supabase.co"
SUPABASE_KEY = "sb_publishable_eHgdfHV6SMQQ-4cLxDiYpA_HTdS-4Cp"

SUPABASE_TABLE_URL = f"{SUPABASE_URL}/rest/v1/orders"

headers_supabase = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json"
}

last_update_id = None


def get_total_orders():
    response = requests.get(
        f"{SUPABASE_TABLE_URL}?select=id",
        headers=headers_supabase
    )

    data = response.json()

    return len(data)


def get_updates():
    global last_update_id

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"

    params = {}

    if last_update_id:
        params["offset"] = last_update_id + 1

    response = requests.get(url, params=params)

    return response.json()


def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    requests.post(url, json={
        "chat_id": chat_id,
        "text": text
    })


print("Bot started...")

while True:

    updates = get_updates()

    if "result" in updates:

        for update in updates["result"]:

            last_update_id = update["update_id"]

            if "message" in update:

                chat_id = update["message"]["chat"]["id"]
                text = update["message"].get("text")

                if text == "/total":

                    total = get_total_orders()

                    send_message(
                        chat_id,
                        f"Всего заказов: {total}"
                    )

    time.sleep(2)

