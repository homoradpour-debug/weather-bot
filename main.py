import requests

TOKEN = "bot166621:f3210f93-57a6-4692-97bc-e13fb48269fb"
CHAT_ID = "Romantic_with_you"

cities = {
    "دزفول": (32.38, 48.40),
    "شوش": (32.19, 48.24),
    "اندیمشک": (32.45, 48.35),
    "اهواز": (31.32, 48.67),
    "آبادان": (30.34, 48.30)
}

WEATHER_CODES = {
    0: "آفتابی / صاف ☀️",
    1: "عمدتاً صاف 🌤",
    2: "نیمه ابری ⛅",
    3: "ابری ☁️",
    45: "مه‌آلود 🌫",
    48: "مه غلیظ 🌫",
    51: "باران ریزه خفیف 🌦",
    53: "باران ریزه متوسط 🌦",
    55: "باران ریزه شدید 🌧",
    61: "باران خفیف 🌧",
    63: "باران متوسط 🌧",
    65: "باران شدید ⛈",
    71: "برف خفیف 🌨",
    73: "برف متوسط 🌨",
    75: "برف شدید ❄️",
    80: "رگبار باران خفیف 🌦",
    81: "رگبار باران متوسط 🌧",
    82: "رگبار باران شدید ⛈",
    95: "رعد و برق ⚡",
    96: "رعد و برق همراه با تگرگ خفیف ⛈",
    99: "رعد و برق همراه با تگرگ شدید ⛈"
}

report_lines = ["🌤 **گزارش لحظه‌ای وضعیت آب‌وهوای خوزستان**\n"]

for city, (lat, lon) in cities.items():
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        res = requests.get(url, timeout=10)
        data = res.json()
        current = data.get("current_weather", {})
        temp = current.get("temperature", "--")
        wind = current.get("windspeed", "--")
        code = current.get("weathercode", -1)
        condition = WEATHER_CODES.get(code, "مشخص نشده")
        
        report_lines.append(
            f"📍 **{city}**\n"
            f"🌡 دما: {temp} درجه\n"
            f"💨 سرعت باد: {wind} km/h\n"
            f"وضعیت: {condition}\n"
            "-------------------"
        )
    except Exception as e:
        report_lines.append(f"📍 **{city}**: خطا در دریافت اطلاعات\n-------------------")

full_message = "\n".join(report_lines)

# ارسال به کانال ایتا
payload = {
    "chat_id": CHAT_ID,
    "text": full_message,
    "parse_mode": "markdown"
}

eitaa_url = f"https://eitaayar.ir/api/{TOKEN}/sendMessage"
res = requests.post(eitaa_url, json=payload, timeout=15)
print("Response:", res.text)
