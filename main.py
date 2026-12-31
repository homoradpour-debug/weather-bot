import os
import random
import time
from datetime import datetime, timezone, timedelta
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
    "تسلیم نشو! اغلب آخرین کلید از دسته کلیدهاست که در را باز می‌کند. 🔑",
    "رویاهات رو دنبال کن، اونا مسیر رو بهتر از هر کسی بلدن. 🌟",
    "هر روز یک شروع جدیده، ازش نهایت استفاده رو ببر. ☀️"
]

def gregorian_to_jalali(gy, gm, gd):
    g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    if gy > 1600:
        jy = 979
        gy -= 1600
    else:
        jy = 0
        gy -= 621
    gy2 = gy + 1 if gm > 2 else gy
    days = (365 * gy) + ((gy2 + 3) // 4) - ((gy2 + 99) // 100) + ((gy2 + 399) // 400) - 80 + gd + g_d_m[gm - 1]
    jy += 33 * (days // 12053)
    days %= 12053
    jy += 4 * (days // 1461)
    days %= 1461
    if days > 365:
        jy += (days - 1) // 365
        days = (days - 1) % 365
    if days < 186:
        jm = 1 + (days // 31)
        jd = 1 + (days % 31)
    else:
        jm = 7 + ((days - 186) // 30)
        jd = 1 + ((days - 186) % 30)
    return jy, jm, jd

def get_persian_date():
    # تنظیم ساعت بر اساس منطقه زمانی ایران (UTC+3:30)
    tehran_tz = timezone(timedelta(hours=3, minutes=30))
    now = datetime.now(tehran_tz)
    
    weekdays = {
        0: "دوشنبه",
        1: "سه‌شنبه",
        2: "چهارشنبه",
        3: "پنج‌شنبه",
        4: "جمعه",
        5: "شنبه",
        6: "یک‌شنبه"
    }
    
    jalali_months = [
        "", "فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور",
        "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"
    ]
    
    jy, jm, jd = gregorian_to_jalali(now.year, now.month, now.day)
    weekday_name = weekdays[now.weekday()]
    
    shamsi_str = f"{weekday_name}، {jd} {jalali_months[jm]} {jy}"
    miladi_str = now.strftime("%Y/%m/%d")
    
    return shamsi_str, miladi_str

def send_quote():
    shamsi_date, miladi_date = get_persian_date()
    selected_quote = random.choice(QUOTES)
    
    # ساخت قالب نهایی پیام
    text = (
        f"📅 {shamsi_date}\n"
        f"🌐 میلادی: {miladi_date}\n"
        f"━━━━━━━━━━━━━━━\n"
        f"🌟 پیام روز:\n\n"
        f"{selected_quote}\n\n"
        f"🆔 @{CHAT_ID}"
    )

    url = f"https://eitaayar.ir/api/{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    print(f"در حال ارسال پیام به کانال {CHAT_ID}...")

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
