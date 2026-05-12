import discord
from discord.ext import tasks
import subprocess
import re
import os
from flask import Flask
from threading import Thread

# --- הגדרת שרת אינטרנט קטן כדי למנוע מ-Render להירדם ---
app = Flask('')
@app.route('/')
def home():
    return "I'm alive!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()
# ---------------------------------------------------

TOKEN = 'MTUwMjMwNzE3OTM4NDkzMDQ1NA.G7G0d9.MNcNMKsVQNWWKDqAQwvw3qqhA85Ab6gMYb8N7o'
CHANNEL_ID = 1494437405653205215 # ה-ID של הערוץ

intents = discord.Intents.default()
client = discord.Client(intents=intents)

ISRAEL_AWS_SERVER = "me-central-1.amazonaws.com"

def check_israel_server():
    try:
        output = subprocess.check_output(["ping", ISRAEL_AWS_SERVER, "-n", "1"], timeout=2).decode("ascii")
        matches = re.findall(r"time=(\d+)ms", output)
        if matches:
            return int(matches[0])
        return None
    except:
        return None

@client.event
async def on_ready():
    print(f'הבוט {client.user} מחובר ומחכה לשרתים בארץ!')
    channel = client.get_channel(CHANNEL_ID)
    if channel:
        await channel.send("🚀 **הבוט עלה לאוויר ב-Render!**\nבודק 24/7 מתי פורטנייט פותחים שרתים בישראל.")
    check_israel_loop.start()

@tasks.loop(minutes=1)
async def check_israel_loop():
    ping = check_israel_server()
    if ping is not None and ping < 20:
        channel = client.get_channel(CHANNEL_ID)
        if channel:
            await channel.send(f"🚨 **שרתי פורטנייט ישראל חוברו!** פינג: `{ping}ms` @everyone")

if __name__ == "__main__":
    keep_alive() # מפעיל את שרת האינטרנט
    client.run(TOKEN)
