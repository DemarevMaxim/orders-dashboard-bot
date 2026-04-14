import requests
import time
from datetime import datetime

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
MY_CHAT_ID = None
last_known_total = 0


def get_total_orders():

    response = requests.get(
        f"{SUPABASE_TABLE_URL}?select=id",
        headers=headers_supabase
    )

    data = response.json()

    return len(data)


def get_today_orders():

    today = datetime.now().strftime("%Y-%m-%d")

    response = requests.get(
        f"{SUPABASE_TABLE_URL}?select=created_at",
        headers=headers_supabase
    )

    data = response.json()

    count = 0

    for order in data:

        created = order.get("created_at")

        if created and today in created:
            count += 1

    return count


def get_last_order():

    response = requests.get(
        f"{SUPABASE_TABLE_URL}?select=order_id,first_name,total_sum&order=created_at.desc&limit=1",
        headers=headers_supabase
    )

    data = response.json()

    if data:

        order = data[0]

        return (
            f"Последний заказ:\n"
            f"ID: {order.get('order_id')}\n"
            f"Имя: {order.get('first_name')}\n"
            f"Сумма: {order.get('total_sum')}"
        )

    return "Нет заказов"


def get_total_sum():

    response = requests.get(
        f"{SUPABASE_TABLE_URL}?select=total_sum",
        headers=headers_supabase
    )

    data = response.json()

    total = 0

    for order in data:

        amount = order.get("total_sum")

        if amount:
            total += amount

    return total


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

last_known_total = get_total_orders()


while True:

    updates = get_updates()

    if "result" in updates:

        for update in updates["result"]:

            last_update_id = update["update_id"]

            if "message" in update:

                chat_id = update["message"]["chat"]["id"]

                MY_CHAT_ID = chat_id

                text = update["message"].get("text")


                if text == "/start" or text == "/help":

                    send_message(
                        chat_id,
                        "Команды:\n"
                        "/total — всего заказов\n"
                        "/today — заказы сегодня\n"
                        "/last — последний заказ\n"
                        "/sum — общая сумма"
                    )


                if text == "/total":

                    total = get_total_orders()

                    send_message(
                        chat_id,
                        f"Всего заказов: {total}"
                    )


                if text == "/today":

                    today_total = get_today_orders()

                    send_message(
                        chat_id,
                        f"Заказов сегодня: {today_total}"
                    )


                if text == "/last":

                    last_order = get_last_order()

                    send_message(
                        chat_id,
                        last_order
                    )


                if text == "/sum":

                    total_sum = get_total_sum()

                    send_message(
                        chat_id,
                        f"Общая сумма заказов: {total_sum}"
                    )


    # --- Проверка новых заказов ---
    if MY_CHAT_ID:

        current_total = get_total_orders()

        if current_total > last_known_total:

            last_order = get_last_order()

            send_message(
                MY_CHAT_ID,
                f"🔔 Новый заказ!\n\n{last_order}"
            )

            last_known_total = current_total

    time.sleep(5)
