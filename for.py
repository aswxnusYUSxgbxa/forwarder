from pyrogram import Client, filters
from pyrogram.types import Message
import asyncio

from pyrogram import Client, filters


API_ID = '12799559'
API_HASH = "077254e69d93d08357f25bb5f4504580"
BOT_TOKEN = "6520550784:AAEFGolfNYAADMNd4JxAqR6rOTXKYLnjDJ8"

SOURCE_CHANNEL =  -1002185292106
DEST_CHANNEL =   -1002764870124

app = Client("forward_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.chat(SOURCE_CHANNEL))
async def forward_to_dest(client, message):
    try:
        await message.copy(chat_id=DEST_CHANNEL)
    except Exception as e:
        print(f"Error: {e}")

print("Bot started... Waiting for messages.")
app.run()
