
import os
import requests
import time

TOKEN = os.getenv("BOT_TOKEN")
URL = f"https://api.telegram.org/bot{TOKEN}"

offset = 0

while True:
    try:
        updates = requests.get(
            f"{URL}/getUpdates",
            params={"offset": offset, "timeout": 30}
        ).json()

        for update in updates.get("result", []):
            offset = update["update_id"] + 1
            message = update.get("message", {})
            chat_id = message.get("chat", {}).get("id")
            text = message.get("text", "")

            if text == "/start":
                requests.post(
                    f"{URL}/sendMessage",
                    data={
                        "chat_id": chat_id,
                        "text": "سلام! ربات سیگنال اسپات آماده راه‌اندازی است. برای دریافت راهنما /help را بزن."
                    }
                )

            elif text == "/help":
                requests.post(
                    f"{URL}/sendMessage",
                    data={
                        "chat_id": chat_id,
                        "text": "دستورات:\n/start شروع\n/help راهنما\n/scan بررسی بازار"
                    }
                )

            elif text == "/scan":
                requests.post(
                    f"{URL}/sendMessage",
                    data={
                        "chat_id": chat_id,
                        "text": "سیستم بررسی بازار در مرحله راه‌اندازی است."
                    }
                )

    except Exception as e:
        print(e)
        time.sleep(5)
