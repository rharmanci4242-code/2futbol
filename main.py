import json
import os
from threading import Thread
import discord
from discord.ext import commands
from flask import Flask

# --- FLASK WEB SUNUCUSU (Render Free uyandırma için) ---
app = Flask(__name__)


@app.route("/")
def home():
    return "Bot aktif."


def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)


# --- VERİ YÖNETİMİ (data.json) ---
DATA_FILE = "data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump({}, f, ensure_ascii=False, indent=4)
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


# --- DISCORD BOT AYARLARI ---
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Bot aktif: {bot.user}")


# =========================================================
# SENİN FUTBOL EKONOMİ BOTU KOMUTLARIN VE KODLARIN BURAYA
# (Kendi komutlarını/fonksiyonlarını buraya yapıştır)
# =========================================================


@bot.command()
async def test(ctx):
    data = load_data()
    await ctx.send(f"Futbol ekonomi botu çalışıyor! Kayıt sayısı: {len(data)}")


# =========================================================

TOKEN = os.environ.get("DISCORD_TOKEN")

if __name__ == "__main__":
    Thread(target=run_web, daemon=True).start()
    bot.run(TOKEN)
