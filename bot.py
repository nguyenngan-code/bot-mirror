import asyncio
import logging
import os
from dataclasses import dataclass

from telethon import TelegramClient, events
from telethon.sessions import StringSession


logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("channel-mirror-bot")


def load_dotenv(path: str = ".env") -> None:
    if not os.path.exists(path):
        return

    with open(path, "r", encoding="utf-8") as env_file:
        for raw_line in env_file:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")

            if key and key not in os.environ:
                os.environ[key] = value


def get_required_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ValueError(f"Missing {name} in environment or .env file.")
    return value


@dataclass(frozen=True)
class Settings:
    api_id: int
    api_hash: str
    phone_number: str
    session_name: str
    string_session: str
    source_channel: str
    target_channels: list[str]

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()

        return cls(
            api_id=parse_int_env("API_ID"),
            api_hash=get_required_env("API_HASH"),
            phone_number=get_required_env("PHONE_NUMBER"),
            session_name=os.getenv("SESSION_NAME", "mirror_session").strip() or "mirror_session",
            string_session=os.getenv("STRING_SESSION", "").strip(),
            source_channel=get_required_env("SOURCE_CHANNEL"),
            target_channels=parse_target_channels(),
        )


def parse_int_env(name: str) -> int:
    raw_value = get_required_env(name)

    try:
        return int(raw_value)
    except ValueError as exc:
        raise ValueError(f"{name} must be a number, got: {raw_value}") from exc


def parse_target_channels() -> list[str]:
    raw_value = os.getenv("TARGET_CHANNELS", "").strip()
    if raw_value:
        channels = parse_channel_list(raw_value)
        if not channels:
            raise ValueError("TARGET_CHANNELS must contain at least one channel.")
        return channels

    fallback_value = os.getenv("TARGET_CHANNEL", "").strip()
    if fallback_value:
        channels = parse_channel_list(fallback_value)
        if not channels:
            raise ValueError("TARGET_CHANNEL must contain at least one channel.")
        return channels

    raise ValueError("Missing TARGET_CHANNELS in environment or .env file.")


def parse_channel_list(raw_value: str) -> list[str]:
    channels = [item.strip() for item in raw_value.split(",") if item.strip()]
    if not channels:
        return []
    return channels


async def repost_message(client: TelegramClient, target, message) -> None:
    text = message.message or ""
    entities = message.entities

    if message.media:
        await client.send_file(
            target,
            file=message.media,
            caption=text or None,
            formatting_entities=entities,
        )
        return

    if text:
        await client.send_message(
            target,
            message=text,
            formatting_entities=entities,
            link_preview=bool(message.web_preview),
        )


async def repost_album(client: TelegramClient, target, messages) -> None:
    files = [item.media for item in messages]
    captions = [(item.message or "") if index == 0 else "" for index, item in enumerate(messages)]

    await client.send_file(
        target,
        file=files,
        caption=captions,
        formatting_entities=messages[0].entities if messages else None,
    )


async def repost_to_targets(client: TelegramClient, targets, message) -> None:
    for target in targets:
        await repost_message(client, target, message)
        logger.info("Reposted message %s to %s", message.id, target.channel_id)


async def repost_album_to_targets(client: TelegramClient, targets, messages) -> None:
    for target in targets:
        await repost_album(client, target, messages)
        logger.info("Reposted album with %s items to %s", len(messages), target.channel_id)


async def run() -> None:
    settings = Settings.from_env()
    session = StringSession(settings.string_session) if settings.string_session else settings.session_name
    client = TelegramClient(session, settings.api_id, settings.api_hash)

    await client.start(phone=settings.phone_number)

    source = await client.get_input_entity(settings.source_channel)
    targets = [
        await client.get_input_entity(target_channel)
        for target_channel in settings.target_channels
    ]

    logger.info("Monitoring source channel: %s", settings.source_channel)
    logger.info("Reposting new posts to %s target channels", len(targets))

    @client.on(events.NewMessage(chats=source))
    async def handle_new_message(event: events.NewMessage.Event) -> None:
        if event.message is None:
            return

        if event.message.grouped_id is not None:
            return

        try:
            await repost_to_targets(client, targets, event.message)
        except Exception:
            logger.exception("Failed to repost message %s", event.message.id)

    @client.on(events.Album(chats=source))
    async def handle_new_album(event: events.Album.Event) -> None:
        try:
            await repost_album_to_targets(client, targets, event.messages)
        except Exception:
            logger.exception("Failed to repost album")

    await client.run_until_disconnected()


def main() -> None:
    try:
        asyncio.run(run())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user.")


if __name__ == "__main__":
    main()
