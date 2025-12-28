import os
import asyncio
from telethon import TelegramClient

api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")

CHANNEL = os.getenv("CHANNEL_USERNAME")
MESSAGE = os.getenv("DM_TEXT", "Hello! Your request is pending. Please wait.")

client = TelegramClient("session", api_id, api_hash)

async def main():
    await client.start()
    print("Client started")

    async for user in client.iter_participants(CHANNEL):
        try:
            await client.send_message(user.id, MESSAGE)
            print(f"DM sent to {user.id}")
            await asyncio.sleep(3)
        except Exception as e:
            print("Skip:", e)

with client:
    client.loop.run_until_complete(main())
