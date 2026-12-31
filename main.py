import datetime
import random
import requests
import jdatetime

TOKEN = "bot166621:f3210f93-57a6-4692-97bc-e13fb48269fb"
CHAT_ID = "@Romantic_with_you"

quotes = [
    "هر روز یک شروع جدیده، امروز رو فوق‌العاده بساز! ✨",
    "رویاهات تاریخ انقضا ندارن، نفس عمیق بکش و پرقدرت ادامه بده. 🚀",
    "تغییرات بزرگ با قدم‌های کوچک و پیوسته ساخته می‌شن. 💪",
    "امروز فرصتیه که دیروز آرزوش رو داشتی؛ پرانرژی باش! ☀️",
    "موفقیت یعنی تکرار لجوجانه کارهای درست. 🌟"
]

shamsi_now = jdatetime.datetime.now()
miladi_now = datetime.datetime.now()

weekdays_fa = ["دوشنبه", "سه‌شنبه", "چهارشنبه", "پنج‌شنبه", "جمعه", "شنبه", "یک‌شنبه"]
day_name = weekdays_fa[miladi_now.weekday()]

selected_quote = random.choice(quotes)

msg = f"""🌸 صبح بخیر! روزت پر از انرژی و اتفاق‌های خوب 🌸

🗓 امروز: {day_name}
📅 تاریخ شمسی: {shamsi_now.strftime('%Y/%m/%d')}
📆 تاریخ میلادی: {miladi_now.strftime('%Y-%m-%d')}

💡 انگیزه امروز:
« {selected_quote} »

روز فوق‌العاده‌ای داشته باشی! ✨
"""

url = f"https://eitaayar.ir/api/{TOKEN}/sendMessage"
data = {
    "chat_id": CHAT_ID,
    "text": msg
}

try:
    res = requests.post(url, json=data, timeout=15)
    print("Status:", res.status_code)
    print("Response:", res.text)
except Exception as e:
    print("Error:", e)
