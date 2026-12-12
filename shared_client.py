# Copyright (c) 2025 devgagan : https://github.com/devgaganin.  
# Modified & rebranded by iamtghelp (https://t.me/iamtghelp)
# Licensed under the GNU General Public License v3.0.  
# See LICENSE file in the repository root for full license text.

from telethon import TelegramClient
from telethon.sessions import MemorySession
from telethon.errors import FloodWaitError
from config import API_ID, API_HASH, BOT_TOKEN, STRING
from pyrogram import Client
from pyrogram.errors import FloodWait
import asyncio
import sys

client = TelegramClient(
    MemorySession(),
    int(API_ID),
    API_HASH,
    connection_retries=10,
    retry_delay=3,
    auto_reconnect=True
)

app = Client(
    "pyrogrambot",
    api_id=int(API_ID),
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    in_memory=True
)

userbot = Client(
    "4gbbot",
    api_id=int(API_ID),
    api_hash=API_HASH,
    session_string=STRING,
    in_memory=True
)

async def start_client():
    # 1. Start Telethon Client safely
    while True:
        try:
            if not client.is_connected():
                await client.start(bot_token=BOT_TOKEN)
            print("Telethon client started...")
            break
        except FloodWaitError as e:
            print(f"Telethon FloodWait: Waiting {e.seconds} seconds...")
            await asyncio.sleep(e.seconds + 5)
        except Exception as e:
            print(f"Telethon error: {e}. Retrying in 10s...")
            await asyncio.sleep(10)

    # 2. Start Userbot if STRING is provided
    if STRING:
        try:
            await userbot.start()
            print("Userbot started...")
        except Exception as e:
            print(f"Check your premium string session, it may be invalid or expired: {e}")
            sys.exit(1)

    # 3. Start Pyrogram Client safely
    while True:
        try:
            await app.start()
            print("Pyro App Started...")
            break
        except FloodWait as e:
            print(f"Pyrogram FloodWait: Waiting {e.value} seconds...")
            await asyncio.sleep(e.value + 5)
        except Exception as e:
            print(f"Pyrogram error: {e}. Retrying in 10s...")
            await asyncio.sleep(10)

    return client, app, userbot
    
