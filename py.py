import requests
import telebot

bot = telebot.TeleBot('токен тг бота')

API_URL = "io.net"
HEADERS = {
    "Authorization": "io.net api",
    "Content-Type": "application/json"
}

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! я  могу помочь тебе с пойском информации и ответами на вапросы")

@bot.message_handler(func=lambda m: True)
def ask_ai(message):
    bot.send_chat_action(message.chat.id, 'typing')


    data = {
        "model": "meta-llama/Llama-3.2-90B-Vision-Instruct",# тут можно заменить ии модель
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": message.text}
        ]
    }

    try:
        response = requests.post(API_URL, headers=HEADERS, json=data, timeout=30)
        ai_text = response.json()['choices'][0]['message']['content']

        if '</think>' in ai_text:
            ai_text = ai_text.split('</think>')[-1].strip()


        bot.reply_to(message, ai_text)

    except Exception as e:
        bot.reply_to(message, "Ошибка. Попробуй патом.")

bot.polling()