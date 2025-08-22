from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackQueryHandler
import requests
from config import TOKEN
import handlers


def main():
    updater = Updater(TOKEN)
    requests.post(f"https://api.telegram.org/bot{TOKEN}/setMyDescription", 
              data={"description": "ob-havo haqida eng songi malumotlarni beradi."})
    dispatcher = updater.dispatcher
    dispatcher.add_handler(CommandHandler('start', handlers.start))

    dispatcher.add_handler(MessageHandler(Filters.text("FERGANA"), handlers.fargona))
    dispatcher.add_handler(MessageHandler(Filters.text("NAMANGAN"), handlers.namangan))
    dispatcher.add_handler(MessageHandler(Filters.text("SAMARKAND"), handlers.samarqand))
    dispatcher.add_handler(MessageHandler(Filters.text("BUKHARO"), handlers.buxoro))
    dispatcher.add_handler(MessageHandler(Filters.text("ANDIJAN"), handlers.andijon))
    dispatcher.add_handler(MessageHandler(Filters.text("NAVOI"), handlers.navoiy))
    dispatcher.add_handler(MessageHandler(Filters.text("QASHQADARYA"), handlers.qashqadaryo))
    dispatcher.add_handler(MessageHandler(Filters.text("SURKHANDARYA"), handlers.surxondaryo))
    dispatcher.add_handler(MessageHandler(Filters.text("JIZZAKH"), handlers.jizzax))
    dispatcher.add_handler(MessageHandler(Filters.text("SYRDARYA"), handlers.sirdaryo))
    dispatcher.add_handler(MessageHandler(Filters.text("KHOREZM"), handlers.xorazm))
    dispatcher.add_handler(MessageHandler(Filters.text("TASHKENT"), handlers.toshkent_viloyat))
    dispatcher.add_handler(MessageHandler(Filters.text("TASHKENT CITY"), handlers.toshkent_shahar))
    dispatcher.add_handler(MessageHandler(Filters.text("QORAQALPOGISTON"), handlers.qoraqalpoq))
    dispatcher.add_handler(MessageHandler(
    Filters.text([
        "Andijan", "Asaka", "Balikchi", "Buston", "Buloqboshi", "Izboskan",
"Jalakuduk", "Kurgontepa", "Marhamat", "Oltinkul", "Pakhtaabad", "Shahrikhan",
"Ulugnor", "Khojaabad",

"Fergana", "Oltiariq", "Bagdad", "Beshariq", "Buvayda", "Dangara",
"Furqat", "Kustepa", "Kuva", "Rishton", "Sokh", "Tashlak", "Uchkurgan",
"Uzbekistan", "Yazyavan", "Kuvasay", "Margilan", "Kokand",

"Namangan", "Chartak", "Chust", "Kosonsoy", "Mingbulak", "Naryn",
"Pap", "Turakurgan", "Uchkurgan", "Uychi", "Yangiqurgan",

"Samarkand", "Bulungur", "Ishtikhon", "Jomboy", "Kattakurgan",
"Kushrabat", "Narpay", "Nurobod", "Akdarya", "Payariq", "Pastdargom",
"Pakhtachi", "Taylak", "Urgut",

"Bukhara", "Bukhara District", "Gijduvan", "Jondor", "Kogon", "Alat",
"Peshku", "Karakul", "Korovulbozor", "Romitan", "Shofirkon", "Vobkent",

"Navoi", "Karmana", "Konimex", "Kiziltepa", "Navbahor",
"Nurota", "Khatirchi", "Zarafshan", "Uchkuduk",

"Karshi", "Chiroqchi", "Dehkanabad", "Guzar", "Kasbi",
"Kitob", "Koson", "Mirishkor", "Muborak", "Nishon",
"Shakhrisabz", "Yakkabog",

"Termez", "Angor", "Bandikhon", "Baysun", "Denov", "Jarkurgan",
"Muzrabot", "Altinsay", "Qiziriq", "Kumkurgan", "Sherobod",
"Shurchi", "Sariosiyo",

"Jizzakh", "Arnasay", "Bakhmal", "Dustlik", "Forish", "Gallaaral",
"Mirzachul", "Pakhtakor", "Yangiabad", "Zafarobod", "Zarbdor",

"Gulistan", "Bayaut", "Hovos", "Mirzaabad", "Akaltin",
"Saykhunabad", "Sardoba", "Syrdarya", "Khovos",

"Urgench", "Bogot", "Gurlan", "Khiva", "Khonka", "Kushkupir",
"Shovot", "Urgench District", "Yangiarik", "Yangibazar", "Hazorasp",

"Bekabad", "Buka", "Bustonlik", "Chinoz", "Qibray", "Ohangaron",
"Oqqurgon", "Parkent", "Piskent", "Quyi Chirchiq", "Yukori Chirchiq",
"Yangiyul", "Zangiata", "Urta Chirchiq",

"Bektemir", "Chilanzar", "Mirzo Ulugbek", "Mirobod", "Olmazar",
"Sergeli", "Shaykhontohur", "Uchtepa", "Yakkasaray", "Yunusobod", "Yashnobod",

"Nukus", "Amudarya", "Beruni", "Chimbay", "Kanlykul",
"Karakalpakstan Qoraozak", "Kegeyli", "Muynak", "Shumanay", "Takhtakupir",
"Turtkul", "Khojayli", "Ellikkala"

    ]
    ),
    handlers.start_end
))
    
    dispatcher.add_handler(MessageHandler(Filters.text("hududni o'zgartirish"), handlers.start))
    dispatcher.add_handler(MessageHandler(Filters.text('aloqa'), handlers.start_end))
    

   
    dispatcher.add_handler(MessageHandler(Filters.text("hozirgi ob-havo"), handlers.hozirgi_obhavo))
    dispatcher.add_handler(MessageHandler(Filters.text("haftalik ob-havo"), handlers.haftalik_obhavo))
    dispatcher.add_handler(MessageHandler(Filters.text("soatlik ob-havo"), handlers.soatlik_obhavo))


    updater.start_polling()
    updater.idle()
   
main()