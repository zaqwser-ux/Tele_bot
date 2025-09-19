import telebot 
from secrets_1 import secrets 
from telebot import types 
import time
import threading
import requests

# Получаем токен из словаря secrets
token = secrets.get("8008666394:AAEylwydUHq5XxMm0siefaqaYJPUC_u5N_s")  # Сначала извлекаем токен

# Проверка, если токен не найден
if token is None:
    print("Ошибка: токен не найден!")
    exit(1)  # Завершаем выполнение программы, если токен не найден

bot = telebot.TeleBot(token)

def delete_webhook():
    url = f"https://api.telegram.org/bot{token}/deleteWebhook"
    response = requests.get(url)
    if response.status_code == 200:
        print("Webhook удален")
    else:
        print(f"Ошибка при удалении webhook: {response.text}")

def check_webhook():
    url = f"https://api.telegram.org/bot{token}/getWebhookInfo"
    response = requests.get(url)
    data = response.json()
    if data['result']['url']:
        print(f"Webhook still active: {data['result']['url']}")
    else:
        print("Webhook is not active")

# Убедись, что webhook удален
delete_webhook()
check_webhook()


@bot.message_handler(commands=['start'])
def start_message(message):
    try:
        video = open('BOT/video.mp4', 'rb')
        bot.send_video(message.chat.id, video, caption=())
        video.close()
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Не удалось загрузить видео: {e}")

    markup = types.InlineKeyboardMarkup()
    action_button = types.InlineKeyboardButton("СМОТРЕТЬ УРОК", url='https://youtu.be/20iNLHfNapk?si=BRu9Lkk9VtOU8c_Y')
    markup.add(action_button)
    
    bot.send_message(
        message.chat.id, 
        text="""<b>ЗАГОВОРИ НА НЕМЕЦКОМ ЗА 15 МИНУТ В ДЕНЬ! 🔥</b>

Эта методика подойдет для всех уровней - от А1 до C1!

<b>Что вы узнаете из видео:</b>
🔻Как заниматься по 15 мин в день и реально прогрессировать в языке
🔻Как легко запоминать новые слова и не забывать их
🔻Как вывести грамматику в речь
🔻Как получить 50+ видео и подкастов для уровней А1-С1

<b>Смотрите видео по этой ссылке https://youtu.be/20iNLHfNapk?si=BRu9Lkk9VtOU8c_Y</b>

<b>Рекомендую смотреть прямо сейчас 👇🏼</b>""",
        parse_mode="HTML",
        reply_markup=markup
    )

    threading.Timer(300.0, delayed_message, args=(message.chat.id,)).start()

def delayed_message(chat_id):
    try:
        video = open('BOT/IMG_3714.mp4', 'rb')
        bot.send_video(chat_id, video, caption=())
        video.close()
    except Exception as e:
        bot.send_message(chat_id, f"❌ Не удалось загрузить видео: {e}")

    text = """<b>Почему ВСЕМ нужно посмотреть это видео?</b>

Я рассказываю, как можно учить немецкий <b>эффективно</b>, а именно:
🔻 получать удовольствие,  а не киснуть за скучными учебниками
🔻 видеть результат, а не зубрить грамматику
🔻 не бояться говорить и выглядеть глупо

В видео я поделилась схемой изучения немецкого на каждый день и <b>решениями для главных проблем</b> — забываются слова, не получается говорить с грамматикой и т.д.

<b>Не откладывайте просмотр, смотрите видео по ссылке https://youtu.be/20iNLHfNapk?si=BRu9Lkk9VtOU8c_Y или жмите на кнопку ниже 👇🏻</b>"""

    markup = types.InlineKeyboardMarkup()
    action_button = types.InlineKeyboardButton("🎬 СМОТРЕТЬ УРОК", url='https://youtu.be/20iNLHfNapk?si=BRu9Lkk9VtOU8c_Y')
    markup.add(action_button)

    bot.send_message(chat_id, text, parse_mode="HTML", reply_markup=markup)

    threading.Timer(1800.0, delayed_message_2, args=(chat_id,)).start()

def delayed_message_2(chat_id): 

    try:
        photo = open('BOT/PODS.jpg', 'rb')
        bot.send_photo(chat_id, photo, caption=())
        photo.close()
    except Exception as e:
        bot.send_message(chat_id, f"❌ Не удалось загрузить видео: {e}")

    text = """<b>Где взять ВИДЕО И ПОДКАСТЫ на немецком?</b>

Этот и другие ценные материалы вы можете получить в этом видео

<b>Что вы получите после просмотра?</b>
🔻пошаговое изучение немецкого языка на каждый день
🔻подборку из 50+ видео и подкастов для всех уровней
🔻возможность присоединиться к <b>бесплатному закрытому телеграм-каналу</b>, где вас ждут 2 недели активного изучения языка

<b>Смотрите урок по ссылке https://youtu.be/20iNLHfNapk?si=BRu9Lkk9VtOU8c_Y</b>

<b>Смотрите урок по кнопке ниже 👇🏼</b>"""

    markup = types.InlineKeyboardMarkup()
    action_button = types.InlineKeyboardButton("🎁 ПОЛУЧИТЬ БОНУСЫ", url='https://youtu.be/20iNLHfNapk?si=BRu9Lkk9VtOU8c_Y')
    markup.add(action_button)

    bot.send_message(chat_id, text, parse_mode="HTML", reply_markup=markup)

    threading.Timer(43200.0, delayed_message_3, args=(chat_id,)).start()

def delayed_message_3(chat_id):

    try:
        photo = open('BOT/PODS_2.jpg', 'rb')
        bot.send_photo(chat_id, photo, caption=())
        photo.close()
    except Exception as e:
        bot.send_message(chat_id, f"❌ Не удалось загрузить видео: {e}")

    text = """<b>ОБЯЗАТЕЛЬНО ПОСМОТРИТЕ ВИДЕО, ЕСЛИ ВЫ</b>

🔻знаете кучу слов, но совсем не используете их в речи
🔻отлично понимаете грамматику, но говорите без нее
🔻не знаете, как преодолеть плато средних уровней

<b>Смотрите видео по кнопке ниже 👇</b>"""

    markup = types.InlineKeyboardMarkup()
    action_button = types.InlineKeyboardButton("СМОТРЕТЬ УРОК", url='https://youtu.be/20iNLHfNapk?si=BRu9Lkk9VtOU8c_Y')
    markup.add(action_button)

    bot.send_message(chat_id, text, parse_mode="HTML", reply_markup=markup)

    threading.Timer(46800.0, delayed_message_4, args=(chat_id,)).start()

def delayed_message_4(chat_id):
    text = """<b>ДОСТУП К ЗАКРЫТОМУ ТЕЛЕГРАМ КАНАЛУ</b>

<b>Всех, кто заполнит анкету, я позову в бесплатный закрытый телеграм-канал</b>

ЧТО БУДЕТ НА КАНАЛЕ?
🔻2 недели огненной прокачки аудирования
🔻мощный буст словарного запаса
🔻разборы грамматики без нудятины
🔻чтение текстов на интересные темы
🔻ответы на ваши вопросы

<b>Заполняйте анкету, чтобы попасть в канал</b>

Те, кто <b>заполнят анкету предзаписи</b>, смогут попасть ко мне на <b>разговорный курс</b> и получат самые лучшие условия.

<b>Заполняйте анкету предзаписи 👇</b>"""

    markup = types.InlineKeyboardMarkup()
    start_button = types.InlineKeyboardButton("🚀 ЗАПОЛНЯЙТЕ АНКЕТУ", url='https://forms.yandex.com/u/67fbc5e25056904c0bb1c93d/')
    markup.add(start_button)

    bot.send_message(chat_id, text, parse_mode="HTML", reply_markup=markup)


bot.polling(none_stop=True, interval=0, timeout=60)



