from telegram import Update, ParseMode, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import CallbackContext


def start(update: Update, context: CallbackContext):
    user = update.effective_user

    update.message.reply_text(
        text=f'*hududni tanlang*',
        # parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["NAMANGAN", "JIZZAX","ANDIJON"],
                ["QASHQADARYO", "BUHORO", "FARG'ONA"],
                ["SIRDARYO", "SURHONDARYO","TOSHKENT SHAHRI"],
                ["SAMARQAND", "XORAZM", "TOSHKENT"],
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
        "Andijon viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Andijon shahri", "Asaka", "Baliqchi"],
                ["Boston", "Buloqboshi", "Izboskan"],
                ["Jalaquduq", "Qorgontepa", "Marhamat"],
                ["Oltinkol", "Paxtaobod", "Shahrixon"],
                ["Ulug'nor", "Xo'jaobod"]
            ],
            resize_keyboard=True
        )
    )

def fargona(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Farg'ona viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Farg'ona shahri", "Oltiariq", "Bag'dod"],
                ["Beshariq", "Buvayda", "Dang'ara"],
                ["Furqat", "Qo'shtepa", "Quva"],
                ["Rishton", "So'x", "Toshloq"],
                ["Uchko'prik", "O'zbekiston", "Yozyovon"],
                ["Quvasoy", "Marg'ilon", "Kokon"]
            ],
            resize_keyboard=True
        )
    )

def namangan(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Namangan viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Namangan shahri", "Chortoq", "Chust"],
                ["Kosonsoy", "Mingbuloq", "Norin"],
                ["Pop", "To'raqo'rg'on", "Uchqo'rg'on"],
                ["Uychi", "Yangiqo'rg'on"]
            ],
            resize_keyboard=True
        )
    )


def samarqand(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Samarqand viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Samarqand shahri", "Bulung'ur", "Ishtixon"],
                ["Jomboy", "Kattaqo'rg'on", "Qo'shrabot"],
                ["Narpay", "Nurobod", "Oqdaryo"],
                ["Payariq", "Pastdarg'om", "Paxtachi"],
                ["Tayloq", "Urgut"]
            ],
            resize_keyboard=True
        )
    )

def buxoro(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Buxoro viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Buxoro shahri", "Buxoro", "G'ijduvon"],
                ["Jondor", "Kogon", "Olot"],
                ["Peshku", "Qorako'l", "Qorovulbozor"],
                ["Romitan", "Shofirkon", "Vobkent"]
            ],
            resize_keyboard=True
        )
    )

def navoiy(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Navoiy viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Navoiy shahri", "Karmana", "Konimex"],
                ["Qiziltepa", "Navbahor", "Nurota"],
                ["Xatirchi", "Zarafshon", "Uchquduq"]
            ],
            resize_keyboard=True
        )
    )

def qashqadaryo(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Qashqadaryo viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Qarshi shahri", "Chiroqchi", "Dehqonobod"],
                ["G'uzor", "Kasbi", "Kitob"],
                ["Koson", "Mirishkor", "Muborak"],
                ["Nishon", "Shahrisabz", "Yakkabogʻ"]
            ],
            resize_keyboard=True
        )
    )

def surxondaryo(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Surxondaryo viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Termiz shahri", "Angor", "Bandixon"],
                ["Boysun", "Denov", "Jarqo'rg'on"],
                ["Muzrabot", "Oltinsoy", "Qiziriq"],
                ["Qumqo'rg'on", "Sherobod", "Sho'rchi"],
                ["Sariosiyo"]
            ],
            resize_keyboard=True
        )
    )

def jizzax(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Jizzax viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Jizzax shahri", "Arnasoy", "Baxmal"],
                ["Do'stlik", "Forish", "G'allaorol"],
                ["Mirzacho'l", "Paxtakor", "Yangiobod"],
                ["Zafarobod", "Zarbdor"]
            ],
            resize_keyboard=True
        )
    )

def sirdaryo(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Sirdaryo viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Guliston shahri", "Boyovut", "Hovos"],
                ["Mirzaobod", "Oqoltin", "Sayxunobod"],
                ["Sardoba", "Sirdaryo", "Xovos"]
            ],
            resize_keyboard=True
        )
    )

def xorazm(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Xorazm viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Urganch shahri", "Bog'ot", "Gurlan"],
                ["Xiva", "Xonqa", "Qo'shko'pir"],
                ["Shovot", "Urganch", "Yangiariq"],
                ["Yangibozor", "Hazorasp"]
            ],
            resize_keyboard=True
        )
    )

def toshkent(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Toshkent viloyati tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Bekobod", "Bo'ka", "Bo'stonliq"],
                ["Chinoz", "Qibray", "Ohangaron"],
                ["Oqqo'rg'on", "Parkent", "Piskent"],
                ["Quyi Chirchiq", "Yuqori Chirchiq", "Yangiyo'l"],
                ["Zangiota", "O'rta Chirchiq"]
            ],
            resize_keyboard=True
        )
    )


def toshkent_shahri(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Toshkent shahri tumanlari:",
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

def qoraqalpogiston(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Qoraqalpog'iston Respublikasi tumanlari:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                ["Nukus shahri", "Amudaryo", "Beruniy"],
                ["Chimboy", "Qanliko'l", "Qorao'zak"],
                ["Kegeyli", "Mo'ynoq", "Shumanay"],
                ["Taxtako'pir", "To'rtko'l", "Xo'jayli"],
                ["Ellikqal'a"]
            ],
            resize_keyboard=True
        )
    )
