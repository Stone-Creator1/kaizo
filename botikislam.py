import telebot
from telebot import types

# --- SAZLAMALAR ---
# 1. @BotFather-dan alan TOKEN-iňizi bärde goýuň:
TOKEN = '8569109664:AAH8BpLTx_xXHTUfc3OAurQlPb-YfLQHnbs'

# 2. Öz telegram ID-ňizi goýuň (Muny @userinfobot arkaly bilip bilersiňiz)
ADMIN_ID = 8460339831  

bot = telebot.TeleBot(TOKEN)

# --- STATISTIKA WE DATA ---
DATA = {
    'holidays': [
        "📅 Oraza Baýramy: 20.03.2026",
        "📅 Gurban Baýramy: 27.05.2026",
        "📅 Gadyr Gijesi: 15.03.2026",
        "📅 Möwlüt Gijesi: 25.08.2026"
    ],
    'prayer_times': {
        'Aşgabat': {'Fajr': '05:45', 'Dhuhr': '13:05', 'Asr': '16:30', 'Maghrib': '18:55', 'Isha': '20:25'},
        'Balkanabat': {'Fajr': '06:05', 'Dhuhr': '13:25', 'Asr': '16:50', 'Maghrib': '19:15', 'Isha': '20:45'},
        'Daşoguz': {'Fajr': '05:50', 'Dhuhr': '13:10', 'Asr': '16:35', 'Maghrib': '19:00', 'Isha': '20:30'},
        'Mary': {'Fajr': '05:35', 'Dhuhr': '12:55', 'Asr': '16:20', 'Maghrib': '18:45', 'Isha': '20:15'},
        'Türkmenabat': {'Fajr': '05:30', 'Dhuhr': '12:50', 'Asr': '16:15', 'Maghrib': '18:40', 'Isha': '20:10'},
    },
    'stats': {
        'users': set(),
        'stars_history': [], 
        'tmt_requests': [],
        'questions': []
    }
}

# --- MENU DÜZÜMLERI ---

def get_main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton('🕌 Namaz Wagtlary')
    btn2 = types.KeyboardButton('📅 Baýramçylyklar')
    btn3 = types.KeyboardButton('💰 Goldaw')
    btn4 = types.KeyboardButton('📞 Admin bilen habarlaş')
    markup.add(btn1, btn2, btn3, btn4)
    return markup

def get_admin_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    markup.add(types.KeyboardButton('📊 Statistika'), types.KeyboardButton('💰 Balans'))
    markup.add(types.KeyboardButton('📝 Namaz Wagtlaryny Üýtget'))
    markup.add(types.KeyboardButton('📝 Baýramçylyklary Üýtget'))
    markup.add(types.KeyboardButton('🔙 Yza'))
    return markup

# --- HANDLERS ---

@bot.message_handler(commands=['start'])
def send_welcome(message):
    DATA['stats']['users'].add(message.from_user.id)
    bot.send_message(
        message.chat.id, 
        f"Assalamu aleýkum, {message.from_user.first_name}! 👋\n\n"
        f"Men Yslam Boty. Size 2026-njy ýylyň namaz wagtlaryny we baýramçylyklaryny hödürleýärin.\n\n"
        f"Botymyzy goldamak üçin 'Goldaw' menýusyny ulanyp bilersiňiz.", 
        reply_markup=get_main_menu()
    )

# YZA DÜWMESI (Iň möhümi - birinji bolmaly)
@bot.message_handler(func=lambda message: message.text == '🔙 Yza')
def back_to_main(message):
    bot.send_message(message.chat.id, "Baş menýu:", reply_markup=get_main_menu())

@bot.message_handler(commands=['admin'])
def admin_start(message):
    if message.from_user.id == ADMIN_ID:
        bot.send_message(message.chat.id, "🔐 Admin Panele hoş geldiňiz!", reply_markup=get_admin_menu())
    else:
        bot.send_message(message.chat.id, "Bagyşlaň, bu buýruk diňe admin üçin.")

# --- ADMIN FUNKSIÝALARY ---

@bot.message_handler(func=lambda message: message.text == '📊 Statistika')
def admin_stats(message):
    if message.from_user.id != ADMIN_ID: return
    
    total_stars = sum(x['amount'] for x in DATA['stats']['stars_history'])
    
    msg = f"📊 **BOT STATISTIKA**\n\n"
    msg += f"👤 Ulanyjylar: {len(DATA['stats']['users'])}\n"
    msg += f"⭐ Jemi Stars: {total_stars}\n"
    msg += f"📝 Soraglar: {len(DATA['stats']['questions'])}\n"
    msg += f"💸 TMT Islegleri: {len(DATA['stats']['tmt_requests'])}\n\n"
    
    msg += "🔻 **Soňky Stars Tölegleri:**\n"
    if not DATA['stats']['stars_history']: msg += " (Ýok)\n"
    for s in DATA['stats']['stars_history'][-5:]:
        msg += f"- {s['user']}: {s['amount']} ⭐\n"
        
    msg += "\n🔻 **Soňky TMT Islegleri:**\n"
    if not DATA['stats']['tmt_requests']: msg += " (Ýok)\n"
    for t in DATA['stats']['tmt_requests'][-5:]:
        msg += f"- {t['user']}: {t['amount']} TMT\n"
        
    bot.send_message(message.chat.id, msg, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == '💰 Balans')
def admin_balance(message):
    if message.from_user.id != ADMIN_ID: return
    
    total_stars = sum(x['amount'] for x in DATA['stats']['stars_history'])
    est_usd = total_stars * 0.013 # Takmynan nyrh
    
    msg = f"💰 **MALYÝE HASABATY**\n\n"
    msg += f"⭐ Jemi Stars: **{total_stars}**\n"
    msg += f"💵 Takmynan: **${est_usd:.2f}**\n\n"
    msg += "ℹ️ **Nädip çykarmaly?**\n"
    msg += "Stars pullaryny çykarmak üçin **Fragment.com** platformasyna giriň we botuňyzy birikdiriň. Ol ýerden TON kriptowalýutasy görnüşinde alyp bilersiňiz."
    
    bot.send_message(message.chat.id, msg, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == '📝 Namaz Wagtlaryny Üýtget')
def admin_prayer_menu(message):
    if message.from_user.id != ADMIN_ID: return
    text = (
        "Namaz wagtlaryny üýtgetmek üçin:\n"
        "/set_time [Şäher] [Namaz] [Wagt]\n"
        "Mysal: `/set_time Aşgabat Fajr 05:00`"
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(commands=['set_time'])
def set_time_cmd(message):
    if message.from_user.id != ADMIN_ID: return
    try:
        parts = message.text.split()
        if len(parts) != 4:
            bot.reply_to(message, "Ýalňyş format.")
            return
        city, prayer, new_time = parts[1], parts[2], parts[3]
        if city in DATA['prayer_times'] and prayer in DATA['prayer_times'][city]:
            DATA['prayer_times'][city][prayer] = new_time
            bot.reply_to(message, f"✅ {city} - {prayer}: {new_time} boldy.")
        else:
            bot.reply_to(message, "⚠️ Şäher ýa-da namaz ady ýalňyş.")
    except Exception as e:
        bot.reply_to(message, str(e))

@bot.message_handler(func=lambda message: message.text == '📝 Baýramçylyklary Üýtget')
def admin_holiday_menu(message):
    if message.from_user.id != ADMIN_ID: return
    text = (
        "Baýramçylyklary üýtgetmek üçin:\n"
        "/set_holiday [Nomer] [Ady we Senesi]\n"
        "Mysal: `/set_holiday 1 Oraza Baýramy: 22.03.2026`\n\n"
        "Sanawy görmek üçin: /holidays"
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(commands=['holidays'])
def list_holidays(message):
    msg = "\n".join(DATA['holidays'])
    bot.send_message(message.chat.id, msg)

@bot.message_handler(commands=['set_holiday'])
def set_holiday_cmd(message):
    if message.from_user.id != ADMIN_ID: return
    try:
        parts = message.text.split(' ', 2)
        idx = int(parts[1]) - 1
        DATA['holidays'][idx] = f"📅 {parts[2]}"
        bot.reply_to(message, "✅ Üýtgedildi.")
    except:
        bot.reply_to(message, "Ýalňyş format.")

# --- MAIN FUNCTIONS ---
@bot.message_handler(func=lambda message: message.text == '🕌 Namaz Wagtlary')
def prayer_main(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    buttons = [types.KeyboardButton(c) for c in DATA['prayer_times'].keys()]
    markup.add(*buttons)
    markup.add(types.KeyboardButton('🔙 Yza'))
    bot.send_message(message.chat.id, "Haýsy şäheriň namaz wagtlary?", reply_markup=markup)

@bot.message_handler(func=lambda message: message.text in DATA['prayer_times'].keys())
def show_city_times(message):
    city = message.text
    times = DATA['prayer_times'][city]
    msg = (
        f"🏙 **{city} - Namaz Wagtlary (2026):**\n\n"
        f"🌄 Daň (Fajr): {times['Fajr']}\n"
        f"☀️ Gün Dogýar: 07:12\n"
        f"🕛 Öýle (Dhuhr): {times['Dhuhr']}\n"
        f"🕒 Ikindi (Asr): {times['Asr']}\n"
        f"🌅 Agşam (Maghrib): {times['Maghrib']}\n"
        f"🌌 Ýatsy (Isha): {times['Isha']}"
    )
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    buttons = [types.KeyboardButton(c) for c in DATA['prayer_times'].keys()]
    markup.add(*buttons)
    markup.add(types.KeyboardButton('🔙 Yza'))
    bot.send_message(message.chat.id, msg, parse_mode='Markdown', reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == '📅 Baýramçylyklar')
def holidays_main(message):
    holidays_str = "\n".join(DATA['holidays'])
    bot.send_message(message.chat.id, f"🗓 **2026-njy ýyl:**\n\n{holidays_str}", parse_mode='Markdown')

# --- GOLDAW ---
@bot.message_handler(func=lambda message: message.text == '💰 Goldaw')
def donate_menu(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("💸 TMT (Manat)", callback_data="pay_tmt"))
    markup.add(types.InlineKeyboardButton("⭐ Telegram Stars", callback_data="pay_stars"))
    bot.send_message(message.chat.id, "Goldaw görnüşini saýlaň:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data in ['pay_tmt', 'pay_stars'])
def donation_handler(call):
    if call.data == 'pay_tmt':
        msg = bot.send_message(call.message.chat.id, "💰 Näçe TMT goldaw berjek? (Diňe san ýazyň)")
        bot.register_next_step_handler(msg, process_tmt_amount)
    elif call.data == 'pay_stars':
        msg = bot.send_message(call.message.chat.id, "⭐ Näçe Stars goldaw berjek? (Diňe san ýazyň)")
        bot.register_next_step_handler(msg, process_stars_amount)

def process_tmt_amount(message):
    if message.text == '🔙 Yza':
        send_welcome(message)
        return
    if not message.text.isdigit():
        bot.send_message(message.chat.id, "⚠️ San ýazyň.")
        return
    
    amount = message.text
    # Log to stats
    DATA['stats']['tmt_requests'].append({
        'user': message.from_user.first_name,
        'amount': amount
    })
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("📞 Admin bilen habarlaş", callback_data="contact_admin_direct"))
    bot.send_message(message.chat.id, f"✅ {amount} TMT goldaw üçin Admin bilen habarlaşyň:", reply_markup=markup)

def process_stars_amount(message):
    if message.text == '🔙 Yza':
        send_welcome(message)
        return
    if not message.text.isdigit():
        bot.send_message(message.chat.id, "⚠️ San ýazyň.")
        return
    
    amount = int(message.text)
    prices = [types.LabeledPrice(label='Goldaw', amount=amount)]
    bot.send_invoice(
        message.chat.id,
        title="Goldaw",
        description=f"{amount} Stars goldaw",
        invoice_payload="donate",
        provider_token="", # Stars üçin boş goýmaly
        currency="XTR",
        prices=prices
    )

@bot.pre_checkout_query_handler(func=lambda query: True)
def checkout(pre_checkout_query):
    bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

@bot.message_handler(content_types=['successful_payment'])
def got_payment(message):
    amount = message.successful_payment.total_amount
    DATA['stats']['stars_history'].append({
        'user': message.from_user.first_name,
        'amount': amount
    })
    bot.send_message(message.chat.id, f"✅ {amount} Stars geldi! Allajan kabul etsin! Sag boluň!")

# --- CONTACT ADMIN ---
@bot.callback_query_handler(func=lambda call: call.data == "contact_admin_direct")
def contact_admin_callback(call):
    msg = bot.send_message(call.message.chat.id, "Soragyňyzy ýazyň:")
    bot.register_next_step_handler(msg, send_message_to_admin)

@bot.message_handler(func=lambda message: message.text == '📞 Admin bilen habarlaş')
def contact_admin_btn(message):
    msg = bot.send_message(message.chat.id, "Soragyňyzy ýazyň:")
    bot.register_next_step_handler(msg, send_message_to_admin)

def send_message_to_admin(message):
    if message.text in ['/start', '🔙 Yza']:
        send_welcome(message)
        return
    
    DATA['stats']['questions'].append({
        'user': message.from_user.first_name,
        'text': message.text
    })
    
    try:
        bot.send_message(ADMIN_ID, f"📩 HAT: {message.from_user.first_name}\n📝 {message.text}")
    except:
        pass # Admin ID nädogry bolsa
    bot.send_message(message.chat.id, "✅ Hat ugradyldy! Admin size tiz wagtda jogap berer.")
    send_welcome(message)

# --- START ---
if __name__ == "__main__":
    bot.infinity_polling()