from pyrogram import Client, filters
from pyrogram.types import Message
import asyncio


API_ID = '12799559'
API_HASH = "077254e69d93d08357f25bb5f4504580"
#SESSION_STRING = "BQAf70YAnP7HVX9jvZHMwKEfRF0ScW-65iFGvnA1Ii6tPU_zZ3OcUhgjxBaGYobPip8FhT7YnsIiDNS9XGY_Jt1QQLJpEuTWoE7bMIfH9qLTZH0ERcLKXVJDuLrTNbUQExcWCDmo2uLyxJg2vgJjQrWUlk0lWLs7zKjTuZ6Yh8ajUssDf2MiqRnGQCFgyZfehbeif0J5FUfl7gX9cq7G75LCWlA5xD5Nx7zZIzWkN_ZHxCuz9GU_zvpupSw8nzbhn1tqBX3RINpEL-dWgFqS23YFJ2kQBB9Kcc8wAAAAHH-nHoAA"
SESSION_NAME = "ub"
FORWARD_PAIRS = [
    (-1002810464808, -1002670401287),
]

app = Client(SESSION_NAME, api_id=API_ID, api_hash=API_HASH)
"""app = Client(
    name="userbot",
    api_id=API_ID,
    api_hash=API_HASH,
    session_string=SESSION_STRING
)
"""
@app.on_message(filters.channel)
async def forward_message(client: Client, message: Message):
    source_id = message.chat.id
    for pair in FORWARD_PAIRS:
        if source_id == pair[0]:
            try:
                if message.media:
                    await message.copy(pair[1])
                else:
                    await client.send_message(
                        pair[1],
                        text=message.text or message.caption,
                        entities=message.entities,
                    )
                print(f"Forwarded message from {pair[0]} to {pair[1]}: ID {message.id}")
            except Exception as e:
                print(f"Error forwarding from {pair[0]} to {pair[1]}: {e}")
            break

print("Userbot is running...")
app.run()
