from telegram import Update, ParseMode, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import CallbackContext
import requests

API_KEY = "c77d6e88934648ac9ad141503252008"
def get_weather(city: str):
    """Berilgan shahar uchun ob-havo ma'lumotini API orqali olish"""
    url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}&lang=uz"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        location = data['location']['name']
        temp = data['current']['temp_c']
        condition = data['current']['condition']['text']
        humidity = data['current']['humidity']
        wind = data['current']['wind_kph']
        return f"📍 {location}\n🌡 Harorat: {temp}°C\n⛅️ Holat: {condition}\n💧 Namlik: {humidity}%\n💨 Shamol: {wind} km/soat"
    else:
        return "❌ Ob-havo ma'lumotini olishda xatolik yuz berdi."


def hozirgi_obhavo(update: Update, context: CallbackContext):
    city = update.message.text  
    weather = get_weather(city)
    update.message.reply_text(weather)


def haftalik_obhavo(update: Update, context: CallbackContext):
    city = update.message.text
    url = f"http://api.weatherapi.com/v1/forecast.json?key={API_KEY}&q={city}&days=7&lang=uz"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        forecast_days = data['forecast']['forecastday']
        text = f"📅 {city} haftalik ob-havo:\n\n"
        for day in forecast_days:
            date = day['date']
            temp_min = day['day']['mintemp_c']
            temp_max = day['day']['maxtemp_c']
            condition = day['day']['condition']['text']
            text += f"{date} - 🌡 {temp_min}°C / {temp_max}°C - {condition}\n"
        update.message.reply_text(text)
    else:
        update.message.reply_text("❌ Haftalik ob-havo ma'lumotini olishda xatolik yuz berdi.")


def soatlik_obhavo(update: Update, context: CallbackContext):
    city = update.message.text
    url = f"http://api.weatherapi.com/v1/forecast.json?key={API_KEY}&q={city}&hours=6&lang=uz"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        hours = data['forecast']['forecastday'][0]['hour']
        text = f"⏰ {city} yaqin 6 soatlik ob-havo:\n\n"
        for h in hours[:6]:
            time = h['time'].split(" ")[1]
            temp = h['temp_c']
            condition = h['condition']['text']
            text += f"{time} - 🌡 {temp}°C - {condition}\n"
        update.message.reply_text(text)
    else:
        update.message.reply_text("❌ Soatlik ob-havo ma'lumotini olishda xatolik yuz berdi.")


def start(update: Update, context: CallbackContext):
    user = update.effective_user

    update.message.reply_text(
        text=f'*hududni tanlang*',
        # parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["NAMANGAN", "JIZZAX","ANDIJON"],
                ["QASHQADARYO", "BUHORO", "FARG'ONA"],
                ["SIRDARYO", "SURHONDARYO","TASHKENT SHAHRI"],
                ["SAMARKAND", "XORAZM", "TASHKENT"],
                ["NAVOIY"],
            ],
            resize_keyboard=True,

        )
    )
def start_end(update: Update, context: CallbackContext):
    user = update.effective_user

    update.message.reply_text(
        text=f"""*Assalomu alaykum /start
Ob-havo botiga hush kelibsiz

🚀 Bu bot orqali O'zbekistonnig barcha hududlaridagi ob-havo ma'lumotini ko'rishingiz mumkin. Bot sizga foyda keltirsa biz hursand bo'lamiz. 

Bot orqali siz, hududingizdagi 3 xil obhavo ma'lumotni bilishingiz mumkin

1️⃣ Hozirgi ob-havo (to'liq ma'lumot)
2️⃣ Haftalik ob-havo
3️⃣ Soatlik ob-havo

📩 Takliflaringiz bo'lsa @huzayfa_ansor ga yuborishingiz mumkin.


Foydali deb bilgan bo'lsangiz yaqinlaringizga ham ulashing
Doimiy ob-havo ma'lumotlari
👉 Ob-havo BOT (https://t.me/Ob_havo_pagoda_uz_bot)*""",

    reply_markup=ReplyKeyboardMarkup(
        keyboard=[
            ["hozirgi ob-havo"],
            ["soatlik ob-havo", "haftalik ob-havo"],
            ["hududni o'zgartirish"],
            ["aloqa"]
        ],
        resize_keyboard=True
    )
)



def aloqa(update: Update, context: CallbackContext):
    update.message.reply_text()

def andijon(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Andijan region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Andijan", "Asaka", "Balikchi"],
                ["Buston", "Buloqboshi", "Izboskan"],
                ["Jalaquduq", "Kurgontepa", "Marhamat"],
                ["Oltinkol", "Pahtaabad", "Shahrikhon"],
                ["Ulugnor", "Khodjaobod"]
            ],
            resize_keyboard=True
        )
    )


def fargona(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Fergana region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Fergana", "Oltiariq", "Bagdad"],
                ["Besharik", "Buvayda", "Dangara"],
                ["Furqat", "Kustepa", "Kuva"],
                ["Rishtan", "Sokh", "Toshloq"],
                ["Uchkurgan", "Uzbekistan", "Yazyavan"],
                ["Quvasoy", "Margilan", "Kokand"]
            ],
            resize_keyboard=True
        )
    )


def namangan(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Namangan region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Namangan", "Chartak", "Chust"],
                ["Kosonsoy", "Mingbulok", "Norin"],
                ["Pop", "Turakurgan", "Uchkurgan"],
                ["Uychi", "Yangikurgan"]
            ],
            resize_keyboard=True
        )
    )



def samarqand(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Samarkand region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Samarkand", "Bulungur", "Ishtikhon"],
                ["Jomboy", "Kattakurgan", "Koshrabot"],
                ["Narpay", "Nurobod", "Oqdaryo"],
                ["Payariq", "Pastdargom", "Paxtachi"],
                ["Tayloq", "Urgut"]
            ],
            resize_keyboard=True
        )
    )


def buxoro(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Bukhara region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Bukhara", "Gijduvon", "Jondor"],
                ["Kogon", "Olot", "Peshku"],
                ["Karakul", "Karaulbazar", "Romitan"],
                ["Shofirkon", "Vobkent"]
            ],
            resize_keyboard=True
        )
    )

def navoiy(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Navoi region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Navoi", "Karmana", "Konimex"],
                ["Kiziltepa", "Navbahor", "Nurota"],
                ["Khatirchi", "Zarafshan", "Uchkuduk"]
            ],
            resize_keyboard=True
        )
    )


def qashqadaryo(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Kashkadarya region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Qarshi", "Chiroqchi", "Dehqonobod"],
                ["Guzar", "Kasbi", "Kitob"],
                ["Koson", "Mirishkor", "Muborak"],
                ["Nishon", "Shahrisabz", "Yakkabog"]
            ],
            resize_keyboard=True
        )
    )

def surxondaryo(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Surkhandarya region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Termiz", "Angor", "Bandixon"],
                ["Boysun", "Denov", "Jarqo'rgon"],
                ["Muzrabot", "Oltinsoy", "Qiziriq"],
                ["Qumqo'rgon", "Sherobod", "Sho'rchi"],
                ["Sariosiyo"]
            ],
            resize_keyboard=True
        )
    )

def jizzax(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Jizzakh region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Jizzakh", "Arnasoy", "Baxmal"],
                ["Do'stlik", "Forish", "G'allaorol"],
                ["Mirzachol", "Paxtakor", "Yangiobod"],
                ["Zafarobod", "Zarbdor"]
            ],
            resize_keyboard=True
        )
    )

def sirdaryo(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Sirdarya region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Guliston", "Boyovut", "Hovos"],
                ["Mirzaobod", "Oqoltin", "Sayxunobod"],
                ["Sardoba", "Sirdaryo", "Xovos"]
            ],
            resize_keyboard=True
        )
    )


def xorazm(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Khorezm region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Urganch", "Bogot", "Gurlan"],
                ["Xiva", "Xonqa", "Qoshko'pir"],
                ["Shovot", "Yangiariq", "Yangibozor"],
                ["Hazorasp"]
            ],
            resize_keyboard=True
        )
    )


def toshkent_viloyat(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Tashkent region districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Bekabad", "Boka", "Bustonliq"],
                ["Chinoz", "Qibray", "Ohangaron"],
                ["Oqqo'rgon", "Parkent", "Piskent"],
                ["Quyi Chirchiq", "Yuqori Chirchiq", "Yangiyo'l"],
                ["Zangiota", "Orta Chirchiq"]
            ],
            resize_keyboard=True
        )
    )


def toshkent_shahar(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Tashkent city districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Bektemir", "Chilonzor", "Mirzo Ulug'bek"],
                ["Mirobod", "Olmazor", "Sergeli"],
                ["Shayxontohur", "Uchtepa", "Yakkasaroy"],
                ["Yunusobod", "Yashnobod"]
            ],
            resize_keyboard=True
        )
    )


def qoraqalpoq(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Republic of Karakalpakstan districts:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Nukus", "Amudaryo", "Beruniy"],
                ["Chimboy", "Qanliko'l", "Qorao'zak"],
                ["Kegeyli", "Mo'ynoq", "Shumanay"],
                ["Taxtako'pir", "To'rtko'l", "Xo'jayli"],
                ["Ellikqala"]
            ],
            resize_keyboard=True
        )
    )