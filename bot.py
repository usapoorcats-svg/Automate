import os
import telebot
import google.generativeai as genai

# গিটহাব সিক্রেট থেকে কীগুলো নেওয়া হচ্ছে
GEMINI_KEY = os.environ.get('GEMINI_API_KEY')
BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN')
CHAT_ID = os.environ.get('TELEGRAM_CHAT_ID')

# এআই সেটআপ
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-pro')
bot = telebot.TeleBot(BOT_TOKEN)

def run_bot():
    try:
        # জেমিনিকে দিয়ে কন্টেন্ট তৈরি
        prompt = "Create a unique content idea for a creator."
        response = model.generate_content(prompt)
        # টেলিগ্রামে পাঠানো
        bot.send_message(CHAT_ID, response.text)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run_bot()
