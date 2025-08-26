from pyrogram import Client, filters
from pyrogram.types import Message
from pyrogram.errors import FloodWait
import asyncio

API_ID = 12799559
API_HASH = "077254e69d93d08357f25bb5f4504580"
BOT_TOKEN = "6520550784:AAEFGolfNYAADMNd4JxAqR6rOTXKYLnjDJ8"

SOURCE_CHANNEL = -1002185292106
DEST_CHANNEL = -1002764870124

app = Client("forward_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# Store albums temporarily
album_store = {}

@app.on_message(filters.chat(SOURCE_CHANNEL))
async def forward_to_dest(client, message: Message):
    try:
        # If message is part of an album
        if message.media_group_id:
            group_id = message.media_group_id

            if group_id not in album_store:
                album_store[group_id] = []

            album_store[group_id].append(message)

            # Wait a little to collect all media in the album
            await asyncio.sleep(1.5)

            # If still there, forward the whole album
            if group_id in album_store:
                try:
                    await client.send_media_group(
                        chat_id=DEST_CHANNEL,
                        media=[
                            msg.to_input_media() for msg in album_store[group_id]
                        ]
                    )
                except FloodWait as e:
                    print(f"⏳ FloodWait: sleeping {e.value}s")
                    await asyncio.sleep(e.value)
                    await client.send_media_group(
                        chat_id=DEST_CHANNEL,
                        media=[
                            msg.to_input_media() for msg in album_store[group_id]
                        ]
                    )
                except Exception as e:
                    print(f"⚠️ Album Error: {e}")

                # Clear after sending
                del album_store[group_id]

        else:
            # Single message (text, photo, video, etc.)
            try:
                await message.copy(chat_id=DEST_CHANNEL)
            except FloodWait as e:
                print(f"⏳ FloodWait: sleeping {e.value}s")
                await asyncio.sleep(e.value)
                await message.copy(chat_id=DEST_CHANNEL)
            except Exception as e:
                print(f"⚠️ Single Msg Error: {e}")

    except Exception as e:
        print(f"⚠️ Outer Error: {e}")

print("🚀 Bot started... Forwarding messages and albums.")
app.run()

