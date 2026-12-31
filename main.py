import random
import requests

# اطلاعات اختصاصی ربات و کانال
TOKEN = "bot166621:f3210f93-57a6-4692-97bc-e13fb48269fb"
CHAT_ID = "LoopStoreShop"

QUOTES = [
    {
        "text": "موفقیت مجموعه‌ای از تلاش‌های کوچک است که هر روز به‌طور مداوم تکرار می‌شوند.",
        "author": "رابرت کالیر"
    },
    {
        "text": "بهترین زمان برای کاشت یک درخت ۲۰ سال پیش بود، دومین زمان مناسب همین الان است.",
        "author": "ضرب‌المثل چینی"
    },
    {
        "text": "سخت‌کوشی مهم است، اما استمرار و باور به هدف، تفاوت اصلی را رقم می‌زند.",
        "author": "استیو جابز"
    },
    {
        "text": "رویاهایت را بساز، وگرنه فرد دیگری تو را برای ساختن رویاهایش استخدام خواهد کرد.",
        "author": "فراه گری"
    },
    {
        "text": "تنها راه انجام کارهای بزرگ این است که کاری را که انجام می‌دهید عاشقانه دوست داشته باشید.",
        "author": "استیو جابز"
    }
]

def send_quote():
    quote = random.choice(QUOTES)

    message = (
        "🌿 <b>نقل‌قول و انگیزه روز</b>\n\n"
        f"<i>«{quote['text']}»</i>\n\n"
        f"✍️ <b>{quote['author']}</b>\n"
        "─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─\n"
        "⚙️ @ScriptKade"
    )

    url = f"https://eitaayar.ir/api/{TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "html"
    }

    try:
        response = requests.post(url, json=payload, timeout=20)
        print("Response:", response.status_code, response.text)
    except Exception as e:
        print("Error sending message:", e)

if __name__ == "__main__":
    send_quote()
