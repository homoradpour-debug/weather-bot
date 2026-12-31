import os
import random
import time
import requests

EITAA_TOKEN = "bot166621:f3210f93-57a6-4692-97bc-e13fb48269fb"
CHAT_ID = "LoopStoreShop"

QUOTES = [
    "موفقیت مجموعه‌ای از تلاش‌های کوچک است که هر روز تکرار می‌شوند. 🌱",
    "کد خوب، مثل بهترین جوک‌ها، نیازی به توضیح نداره! 💻✨",
    "امروز رو بساز؛ آینده در دستان کدهاییه که امروز می‌زنی! 🚀",
    "مشکلات فرصت‌هایی هستند در لباس مبدل؛ خطای برنامه هم یک فرصت یادگیریه! 💡",
    "بزرگ‌ترین ریسک، ریسک نکردن است. رویاهات رو به واقعیت تبدیل کن! 🎯",
    "قدم‌های کوچک امروز، موفقیت‌های بزرگ فردا رو رقم می‌زنن. ☀️",
    "تلاش مداوم کلید باز کردن تمام درهای بسته‌ست. پرانرژی ادامه بده! ☕"
]

def send_quote():
    quote = random.choice(QUOTES)
    
    text = f"""╭───  ✨ <b>انرژی مثبت امروز</b> ✨ ───╮
│
│  « {quote} »
│
│  ☕️ روزت رو پرانرژی و هدفمند شروع کن!
╰────────────────────────╯
⚙️ @{CHAT_ID}"""

    url = f"https://eitaayar.ir/api/{EITAA_TOKEN}/sendMessage"
    payload = {
        'chat_id': CHAT_ID,
        'text': text,
        'parse_mode': 'html'
    }
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    }

    # ۳ بار تلاش برای ارسال با تایم‌اوت بالا
    for attempt in range(1, 4):
        try:
            print(f"تلاش شماره {attempt} برای ارسال...")
            response = requests.post(url, json=payload, headers=headers, timeout=60)
            print("Response:", response.status_code, response.text)
            if response.status_code == 200:
                print("پیام با موفقیت ارسال شد!")
                break
        except Exception as e:
            print(f"خطا در تلاش {attempt}: {e}")
            if attempt < 3:
                time.sleep(5)

if __name__ == "__main__":
    send_quote()
