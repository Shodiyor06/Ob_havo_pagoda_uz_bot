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

    dispatcher.add_handler(MessageHandler(Filters.text("FARGONA"), handlers.fargona))
    dispatcher.add_handler(MessageHandler(Filters.text("NAMANGAN"), handlers.namangan))
    dispatcher.add_handler(MessageHandler(Filters.text("SAMARQAND"), handlers.samarqand))
    dispatcher.add_handler(MessageHandler(Filters.text("BUXORO"), handlers.buxoro))
    dispatcher.add_handler(MessageHandler(Filters.text("ANDIJON"), handlers.andijon))
    dispatcher.add_handler(MessageHandler(Filters.text("NAVOIY"), handlers.navoiy))
    dispatcher.add_handler(MessageHandler(Filters.text("QASHQADARYO"), handlers.qashqadaryo))
    dispatcher.add_handler(MessageHandler(Filters.text("SURXONDARYO"), handlers.surxondaryo))
    dispatcher.add_handler(MessageHandler(Filters.text("JIZZAX"), handlers.jizzax))
    dispatcher.add_handler(MessageHandler(Filters.text("SIRDARYO"), handlers.sirdaryo))
    dispatcher.add_handler(MessageHandler(Filters.text("XORAZM"), handlers.xorazm))
    dispatcher.add_handler(MessageHandler(Filters.text("TOSHKENT VILOYATI"), handlers.toshkent))
    dispatcher.add_handler(MessageHandler(Filters.text("TOSHKENT SHAHRI"), handlers.toshkent_shahri))
    dispatcher.add_handler(MessageHandler(Filters.text("QORAQALPOGISTON"), handlers.qoraqalpogiston))
    dispatcher.add_handler(MessageHandler(
    Filters.text([
        "Andijon shahri","Asaka","Baliqchi","Bo'ston","Buloqboshi","Izboskan",
        "Jalaquduq","Qo'rg'ontepa","Marhamat","Oltinko'l","Paxtaobod","Shahrixon",
        "Ulug'nor","Xo'jaobod",

        "Farg'ona shahri","Oltiariq","Bag'dod","Beshariq","Buvayda","Dang'ara",
        "Furqat","Qo'shtepa","Quva","Rishton","So'x","Toshloq","Uchko'prik",
        "O'zbekiston","Yozyovon","Quvasoy","Marg'ilon","Kokon",

        "Namangan shahri","Chortoq","Chust","Kosonsoy","Mingbuloq","Norin",
        "Pop","To'raqo'rg'on","Uchqo'rg'on","Uychi","Yangiqo'rg'on",

        "Samarqand shahri","Bulung'ur","Ishtixon","Jomboy","Kattaqo'rg'on",
        "Qo'shrabot","Narpay","Nurobod","Oqdaryo","Payariq","Pastdarg'om",
        "Paxtachi","Tayloq","Urgut",

        "Buxoro shahri","Buxoro","G'ijduvon","Jondor","Kogon","Olot",
        "Peshku","Qorako'l","Qorovulbozor","Romitan","Shofirkon","Vobkent",

        "Navoiy shahri","Karmana","Konimex","Qiziltepa","Navbahor",
        "Nurota","Xatirchi","Zarafshon","Uchquduq",

        "Qarshi shahri","Chiroqchi","Dehqonobod","G'uzor","Kasbi",
        "Kitob","Koson","Mirishkor","Muborak","Nishon",
        "Shahrisabz","Yakkabog'",

        "Termiz shahri","Angor","Bandixon","Boysun","Denov","Jarqo'rg'on",
        "Muzrabot","Oltinsoy","Qiziriq","Qumqo'rg'on","Sherobod",
        "Sho'rchi","Sariosiyo",

        "Jizzax shahri","Arnasoy","Baxmal","Do'stlik","Forish","G'allaorol",
        "Mirzacho'l","Paxtakor","Yangiobod","Zafarobod","Zarbdor",

        "Guliston shahri","Boyovut","Hovos","Mirzaobod","Oqoltin",
        "Sayxunobod","Sardoba","Sirdaryo","Xovos",

        "Urganch shahri","Bog'ot","Gurlan","Xiva","Xonqa","Qo'shko'pir",
        "Shovot","Urganch","Yangiariq","Yangibozor","Hazorasp",

        "Bekobod","Boka","Bo'stonliq","Chinoz","Qibray","Ohangaron",
        "Oqqo'rg'on","Parkent","Piskent","Quyi Chirchiq","Yuqori Chirchiq",
        "Yangiyo'l","Zangiota","O'rta Chirchiq",

        "Bektemir","Chilonzor","Mirzo Ulug'bek","Mirobod","Olmazor",
        "Sergeli","Shayxontohur","Uchtepa","Yakkasaroy","Yunusobod","Yashnobod",

        "Nukus shahri","Amudaryo","Beruniy","Chimboy","Qanliko'l",
        "Qorao'zak","Kegeyli","Mo'ynoq","Shumanay","Taxtako'pir",
        "To'rtko'l","Xo'jayli","Ellikqal'a"
    ]
        
    
    ),
    handlers.start_end
))
    
    dispatcher.add_handler(MessageHandler(Filters.text("hududni o'zgartirish"), handlers.start))
    dispatcher.add_handler(MessageHandler(Filters.text('aloqa'), handlers.start_end))
    
    updater.start_polling()
    updater.idle()
   
main()