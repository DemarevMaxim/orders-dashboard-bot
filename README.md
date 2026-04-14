# Orders Dashboard Bot

Проект для загрузки заказов из Retail API, сохранения в Supabase и отображения статистики через Dashboard и Telegram-бота.

## Функциональность

- Загрузка заказов из Retail API  
- Сохранение данных в Supabase  
- Веб-дашборд с графиком заказов  
- Telegram-бот с командами:  
  - /total — всего заказов  
  - /today — заказы сегодня  
  - /last — последний заказ  
  - /sum — общая сумма  
- Автоматические уведомления о новых заказах  

## Используемые технологии

- Python  
- Supabase  
- REST API  
- Telegram Bot API  
- HTML / JavaScript (Dashboard)  

## Структура проекта

retail_test/
├── retail_to_supabase.py   # загрузка заказов  
├── telegram_bot.py         # Telegram-бот  
├── upload_orders.py        # обработка заказов  
├── dashboard/              # веб-дашборд  
│   └── index.html  
├── mock_orders.json        # тестовые данные  

## Запуск проекта

### 1. Установить зависимости

pip install requests

### 2. Запустить загрузку заказов

python retail_to_supabase.py

### 3. Запустить Telegram-бота

python telegram_bot.py

### 4. Запустить Dashboard

cd dashboard  
python -m http.server 8000  

Открыть в браузере:

http://localhost:8000

## Возможности Telegram-бота

- /total — показывает общее количество заказов  
- /today — показывает количество заказов за сегодня  
- /last — показывает последний заказ  
- /sum — показывает общую сумму заказов  

## Автор

Maxim Demarev  
GitHub: https://github.com/DemarevMaxim
