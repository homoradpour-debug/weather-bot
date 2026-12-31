import os
import random
import requests

BOT_TOKEN = os.getenv("EITAA_BOT_TOKEN")
CHAT_ID = os.getenv("EITAA_CHAT_ID")

QUOTES = [
    "«موفقیت اتفاقی نیست؛ نتیجه پشتکار، یادگیری از خطاها و شروع دوباره است.»",
    "«کوچک‌ترین قدم رو به جلو، از بزرگ‌ترین تصمیم‌هایی که فقط در فکر می‌مانند بهتر است.»",
    "«هر روز یک شروع تازه است؛ امروز کد بهتری نسبت به دیروز بنویس!»",
    "«تفاوت افراد موفق با دیگران، ادامه دادن درست در جایی است که بقیه متوقف می‌شوند.»",
    "«به فرآیند اعتماد کن؛ تلاش‌های امروزت نتایج فردای تو را رقم می‌زند.»"
]

def send_daily_message():
    selected_quote = random.choice(QUOTES)

    message_text = f"""┌─────────────────────────┐
    ☀️ انرژی مثبت امروز
└─────────────────────────┘

✨ {selected_quote}

☕️ یک فنجان قهوه، چند خط کد تمیز و اراده‌ای محکم برای ساختن بهترین‌ها.

🚀 امروزت رو عالی بساز!
──────────────
⚙️ @Loop_Store_Shop"""

    url = f"https://eitaayar.ir/api/{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message_text
    }

    response = requests.post(url, data=payload)
    print("Response:", response.text)

if __name__ == "__main__":
    send_daily_message()
