import os
import telebot
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
TOKEN = os.getenv("TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize bot and Gemini
bot = telebot.TeleBot(TOKEN)
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-pro")

@bot.message_handler(commands=['start'])
def start(message):
    welcome = """🎉 Welcome to Ice Bot 🔥

Send any request and I'll reply with content.
Example: Write caption for selling iPhone in Lagos
"""
    bot.reply_to(message, welcome)

@bot.message_handler(func=lambda message: True)
def reply(message):
    try:
        # Send user text to Gemini
        response = model.generate_content(message.text)
        # Reply with AI-generated text
        bot.reply_to(message, response.text)
    except Exception as e:
        bot.reply_to(message, f"⚠️ Error: {e}")

print("🤖 Ice Bot is running...")
bot.infinity_polling()
