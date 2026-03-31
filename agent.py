import telebot
from telebot import apihelper

apihelper.CONNECT_TIMEOUT = 30
apihelper.READ_TIMEOUT = 30

TOKEN = "8778325957:AAH5cidIBsik7ALNkZkQs06RQ515_odSpky"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, """
🍕 *ABBOTT PIZZA RAWALPINDI*
Khush Amdeed!

Apna order karne ke liye neeche se option chunye:

1 - Pizza Order
2 - Burger Order
3 - Deals Dekhna
4 - Delivery Info
5 - Call Karna

Sirf number likho!
    """, parse_mode='Markdown')

@bot.message_handler(func=lambda message: True)
def handle(message):
    text = message.text.strip()

    if text == "1":
        bot.send_message(message.chat.id, """
🍕 *PIZZA MENU*

- Chicken Pizza
- Beef Pizza
- Vege Pizza
- Flavored Pizza

Size aur qeemat:
- Small  - Rs. 350
- Medium - Rs. 550
- Large  - Rs. 750

Order ke liye call karein:
📞 0311-7878222
        """, parse_mode='Markdown')

    elif text == "2":
        bot.send_message(message.chat.id, """
🍔 *BURGER MENU*

- Chicken Burger - Rs. 250
- Beef Burger    - Rs. 300
- Special Burger - Rs. 350

Order ke liye call karein:
📞 0311-7878222
        """, parse_mode='Markdown')

    elif text == "3":
        bot.send_message(message.chat.id, """
🎉 *ABBOTT PIZZA DEALS*

Deal 1: 1 Large Pizza + 1 Burger = Rs. 950
Deal 2: 2 Medium Pizza = Rs. 900
Deal 3: Family Deal = Rs. 1800

Order ke liye call karein:
📞 0311-7878222
        """, parse_mode='Markdown')

    elif text == "4":
        bot.send_message(message.chat.id, """
🚗 *DELIVERY INFO*

✅ 500 meter tak: BILKUL FREE!
📍 500 meter se zyada: Rs. 50
⏰ Delivery time: 30-45 minutes
📞 0311-7878222
        """, parse_mode='Markdown')

    elif text == "5":
        bot.send_message(message.chat.id, """
📞 *ABBOTT PIZZA CALL*

Abhi call karein:
0311-7878222

⏰ Timing: 12 PM - 12 AM
        """, parse_mode='Markdown')

    else:
        bot.send_message(message.chat.id, """
❌ Galat option!

Sirf ye numbers likho:
1 - Pizza Order
2 - Burger Order
3 - Deals
4 - Delivery Info
5 - Call
        """)

print("Abbott Pizza Bot Chal Raha Hai! 🍕")
bot.polling(none_stop=True, timeout=60)