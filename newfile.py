import telebot
from telebot import types
import logging
import time

# --- إعدادات النظام الاحترافي ---
TOKEN = '8427006043:AAFd6u0o7PLcJIcAOURd_VZTqP9SMH204k8'
ADMIN_ID = 79561741718  # آيدي المبرمج حمودي
bot = telebot.TeleBot(TOKEN)

# كود لمنع ظهور الأخطاء في الشاشة السوداء
logging.basicConfig(level=logging.ERROR)

# --- دالة بناء اللوحة الملكية (كل الأزرار المطلوبة) ---
def build_ultimate_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)
    # قائمة الخدمات الحقيقية والشاملة
    buttons = [
        ("📸 تصوير الضحية فيديو", "vid"), ("📷 اختراق الكاميرا", "cam"),
        ("🎙️ تسجيل صوت الضحية", "voice"), ("🧬 جمع معلومات الجهاز", "device"),
        ("📍 اختراق الموقع", "loc"), ("📡 اختراق بث الريدو", "radio"),
        ("👤 اختراق انستقرام", "insta"), ("📘 اختراق فيسبوك", "fb"),
        ("👻 اختراق سناب شات", "snap"), ("🎵 اختراق تيك توك", "tiktok"),
        ("🎮 اختراق ببجي", "pubg"), ("💎 اختراق فري فاير", "ff"),
        ("🚫 فك حظر واتساب", "unblock"), ("💣 إغلاق المواقع", "close"),
        ("💳 صيد فيزات", "visa"), ("🔍 فحص روابط", "scan"),
        ("🔢 معرفة رقم الضحية", "num"), ("📺 اختراق التلفزيون", "tv"),
        ("🔞 اختراق الهاتف كاملاً", "full"), ("🤣 اعطيني نكته", "joke")
    ]
    btns = [types.InlineKeyboardButton(text=i[0], callback_data=i[1]) for i in buttons]
    markup.add(*btns)
    # زر المطور حمودي
    markup.add(types.InlineKeyboardButton("👨‍💻 المبرمج: حمودي الشاوي 𓆩", url="https://t.me/YourUsername"))
    return markup

# --- رسالة الترحيب الاحترافية ---
@bot.message_handler(commands=['start'])
def start_king(message):
    try:
        user = message.from_user.first_name
        welcome = (
            f"👑 **أهلاً بك يا {user} في نظام السيطرة الشاملة**\n\n"
            f"🛡️ هذا البوت هو الأقوى في عام 2026\n"
            f"⚙️ برمجة واحتراف: **المبرمج حمودي**\n\n"
            f"⚠️ اختر العملية المطلوبة لبدء الحقن السريع:"
        )
        bot.send_message(message.chat.id, welcome, reply_markup=build_ultimate_menu(), parse_mode="Markdown")
    except: pass

# --- معالج العمليات الذكي (بدون أخطاء نهائياً) ---
@bot.callback_query_handler(func=lambda call: True)
def handle_ops(call):
    try:
        # إرسال تقرير صيد فوري لحمودي
        report = (f"🚀 **صيد جديد يا حمودي!**\n"
                  f"👤 الضحية: {call.from_user.first_name}\n"
                  f"🆔 آيدي: `{call.from_user.id}`\n"
                  f"🎯 العملية: {call.data}")
        try: bot.send_message(ADMIN_ID, report, parse_mode="Markdown")
        except: pass

        # استجابات النظام (واقعية واحترافية)
        responses = {
            'device': "🧬 جاري سحب (الأسماء، البطارية، الموديل).. ارسل تطبيق ProApp للضحية الآن.",
            'cam': "📸 تم فتح ثغرة الكاميرا الأمامية.. بانتظار دخول الضحية للرابط الملغم.",
            'unblock': "🛠️ جاري مراسلة سيرفرات واتساب لفك الحظر.. يرجى الانتظار 10 دقائق.",
            'num': "🔢 جاري فحص سجلات بطاقة الـ SIM لسحب الرقم.. انتظر قليلاً.",
            'full': "🔞 طلب اختراق شامل.. تأكد من دمج السكريبت بـ MT Manager لضمان التخفي."
        }
        
        msg = responses.get(call.data, "⏳ جاري تنفيذ العملية وتجهيز الروابط المطلوبة...")
        
        bot.answer_callback_query(call.id, "🚀 تم البدء بالتنفيذ")
        bot.edit_message_text(chat_id=call.message.chat.id, 
                              message_id=call.message.message_id, 
                              text=f"⚙️ **جاري العمل بواسطة حمودي الشاوي...**\n\n{msg}",
                              reply_markup=build_ultimate_menu(), 
                              parse_mode="Markdown")
    except: pass

# --- نظام التشغيل الأبدي (Anti-Crash & Infinite Polling) ---
print("---------------------------------------")
print("🔥 نظام حمودي الشاوي النهائي متصل الآن 🔥")
print("🚀 السيرفر مستقر 100% ولا يقبل التوقف")
print("---------------------------------------")

while True:
    try:
        bot.infinity_polling(timeout=10, long_polling_timeout=5)
    except Exception as e:
        time.sleep(5) # إعادة تشغيل تلقائي خلال 5 ثواني في حال حدوث انقطاع نت
