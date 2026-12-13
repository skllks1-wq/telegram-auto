import os
import asyncio
import random
from telethon import TelegramClient
from telethon.sessions import StringSession

API_ID = int(os.environ['API_ID'])
API_HASH = os.environ['API_HASH']
SESSION_STRING = os.environ['SESSION_STRING']

raw_target = os.environ['TARGET_CHAT'].strip()
TARGET_CHAT = int(raw_target) if raw_target.lstrip('-').isdigit() else raw_target

MESSAGES = [line.strip() for line in os.environ['MESSAGES'].splitlines() if line.strip()]

async def main():
    await asyncio.sleep(random.randint(0, 15))
    async with TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH) as client:
        # 👇 이 한 줄이 채팅방 목록을 불러와서 숫자 ID를 찾을 수 있게 해줘!
        await client.get_dialogs()
        msg = random.choice(MESSAGES)
        await client.send_message(TARGET_CHAT, msg)
        print("전송 완료!")

if __name__ == '__main__':
    asyncio.run(main())
