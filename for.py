
from pyrogram import Client, filters
from pyrogram.types import Message, InputMediaPhoto, InputMediaVideo
from pyrogram.errors import FloodWait
import asyncio

API_ID = 12799559
API_HASH = "077254e69d93d08357f25bb5f4504580"
BOT_TOKEN = "6520550784:AAEFGolfNYAADMNd4JxAqR6rOTXKYLnjDJ8"

SOURCE_CHANNEL = -1002185292106
DEST_CHANNEL = -1002764870124

app = Client("forward_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

album_store = {}

@app.on_message(filters.chat(SOURCE_CHANNEL))
async def forward_to_dest(client, message: Message):
    try:
        if message.media_group_id:
            group_id = message.media_group_id

            if group_id not in album_store:
                album_store[group_id] = []

            album_store[group_id].append(message)

            # wait a little to collect all media in the album
            await asyncio.sleep(1.5)

            if group_id in album_store:
                try:
                    media_group = []
                    for i, msg in enumerate(album_store[group_id]):
                        if msg.photo:
                            media = InputMediaPhoto(
                                msg.photo.file_id,
                                caption=msg.caption if i == 0 else None
                            )
                        elif msg.video:
                            media = InputMediaVideo(
                                msg.video.file_id,
                                caption=msg.caption if i == 0 else None
                            )
                        else:
                            continue
                        media_group.append(media)

                    if media_group:
                        await client.send_media_group(chat_id=DEST_CHANNEL, media=media_group)

                except FloodWait as e:
                    print(f"⏳ FloodWait: sleeping {e.value}s")
                    await asyncio.sleep(e.value)
                except Exception as e:
                    print(f"⚠️ Album Error: {e}")

                del album_store[group_id]

        else:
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
