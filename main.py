import requests

# اطلاعات ربات و کانال ایتا
TOKEN = "bot166621:f3210f93-57a6-4692-97bc-e13fb48269fb"
CHAT_ID = "Romantic_with_you"

# شهرهای خوزستان و مختصات آن‌ها
cities = {
    "دزفول": {"lat": 32.38, "lon": 48.40},
    "اندیمشک": {"lat": 32.45, "lon": 48.35},
    "شوش": {"lat": 32.18, "lon": 48.24},
    "اهواز": {"lat": 31.32, "lon": 48.68},
    "آبادان": {"lat": 30.33, "lon": 48.30}
}

# کدهای وضعیت هوا
weather_codes = {
    0: "آفتابی و صاف ☀️",
    1: "عمدتاً صاف 🌤",
    2: "نیمه ابری ⛅",
    3: "ابری ☁️",
    45: "مه‌آلود 🌫",
    51: "باران ریز 🌦",
    61: "باران ملایم 🌧",
    63: "بارش باران 🌧",
    71: "بارش برف 🌨",
    95: "رعد و برق ⛈"
}

msg = "🌦 **وضعیت آب و هوای شهرهای خوزستان:**\n\n"

for city, coords in cities.items():
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={coords['lat']}&longitude={coords['lon']}&current=temperature_2m,weather_code,wind_speed_10m&timezone=Asia/Tehran"
        res = requests.get(url, timeout=10).json()
        current = res["current"]
        
        temp = current["temperature_2m"]
        code = current["weather_code"]
        wind = current["wind_speed_10m"]
        status = weather_codes.get(code, "نامشخص")
        
        msg += f"📍 **{city}:**\n"
        msg += f"🌡 دمای فعلی: {temp}°C\n"
        msg += f"وضعیت: {status}\n"
        msg += f"💨 سرعت باد: {wind} km/h\n"
        msg += "──────────────\n"
    except Exception as e:
        msg += f"📍 **{city}:** خطا در دریافت اطلاعات\n──────────────\n"

msg += "\n کانال ما: @Romantic_with_you"

# ارسال به ایتا از طریق ایتایار
eitaa_url = f"https://eitaayar.ir/api/{TOKEN}/sendMessage"
data = {
    "chat_id": CHAT_ID,
    "text": msg
}

response = requests.post(eitaa_url, data=data)
print("پاسخ ایتا:", response.text)
