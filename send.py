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

# Secrets에서 줄바꿈 기준으로 메시지 목록 불러오기
MESSAGES = [line.strip() for line in os.environ['MESSAGES'].splitlines() if line.strip()]

async def main():
    await asyncio.sleep(random.randint(0, 15))
    async with TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH) as client:
        msg = random.choice(MESSAGES)
        await client.send_message(TARGET_CHAT, msg)
        # 공개 로그에 메시지 내용이 남지 않도록 완료 여부만 출력
        print("전송 완료!")

if __name__ == '__main__':
    asyncio.run(main())
