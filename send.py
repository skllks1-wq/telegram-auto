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

# 👇 여기 따옴표 안의 문구만 모모가 보낼 내용으로 바꿔줘!
MESSAGES = [
    "5개 브라우저 실제 상태 점검하고 응모 계속 진행해줘.",
    "5개 브라우저 실제 상태 점검하고 응모 유휴 상태 없이 진행해",
    "유휴 없이 응모 속행해",
]

async def main():
    await asyncio.sleep(random.randint(0, 60))
    async with TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH) as client:
        msg = random.choice(MESSAGES)
        await client.send_message(TARGET_CHAT, msg)
        print(f"전송 완료: {msg}")

if __name__ == '__main__':
    asyncio.run(main())
