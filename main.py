import os
import random
import time
import requests

# اطلاعات ربات و کانال
BOT_TOKEN = "bot166621:f3210f93-57a6-4692-97bc-e13fb48269fb"
CHAT_ID = "Loop_Store_Shop"

# لیست جملات انگیزشی و روزانه
QUOTES = [
    "موفقیت مجموعه‌ای از تلاش‌های کوچک است که هر روز تکرار می‌شوند. ✨",
    "امروز فرصتی تازه برای ساختن آینده‌ای بهتر است. قوی شروع کن! 💪",
    "تغییرات بزرگ با قدم‌های کوچک آغاز می‌شوند. صبور باش و ادامه بده. 🚀",
    "به خودت و توانایی‌هات ایمان داشته باش، هیچ غیرممکنی وجود نداره. 🌱",
    "بهترین زمان برای شروع، دیروز بود؛ دومین زمان مناسب، همین الان است! ⏳",
    "تسلیم نشو! اغلب آخرین کلید از دسته کلیدهاست که در را باز می‌کند. 🔑"
]

def send_quote():
    selected_quote = random.choice(QUOTES)
    text = f"🌟 پیام روز:\n\n{selected_quote}\n\n🆔 @{CHAT_ID}"

    url = f"https://eitaayar.ir/api/{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    print(f"در حال ارسال پیام به کانال {CHAT_ID}...")

    # تلاش مجدد در صورت قطعی اینترنت سرور
    for attempt in range(1, 4):
        try:
            response = requests.post(url, json=payload, headers=headers, timeout=60)
            print(f"کد وضعیت پاسخ: {response.status_code}")
            print(f"متن پاسخ سرور: {response.text}")
            
            if response.status_code == 200:
                print("✅ پیام با موفقیت ارسال شد.")
                break
            else:
                print(f"⚠️ تلاش {attempt} ناموفق بود.")
        except Exception as e:
            print(f"⚠️ خطای اتصال در تلاش {attempt}: {e}")
        
        if attempt < 3:
            time.sleep(5)

if __name__ == "__main__":
    send_quote()
