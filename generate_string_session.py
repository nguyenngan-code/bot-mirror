import asyncio

from telethon import TelegramClient
from telethon.sessions import StringSession

from bot import get_required_env, load_dotenv, parse_int_env


async def main() -> None:
    load_dotenv()

    api_id = parse_int_env("API_ID")
    api_hash = get_required_env("API_HASH")
    phone_number = get_required_env("PHONE_NUMBER")

    client = TelegramClient(StringSession(), api_id, api_hash)
    await client.start(phone=phone_number)

    session_string = client.session.save()
    print("\nSTRING_SESSION:\n")
    print(session_string)

    await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
