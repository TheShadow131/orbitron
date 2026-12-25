"""Entry point module."""

from os import getenv

from discord import Intents
from discord.ext.commands import Bot
from dotenv import load_dotenv

intents = Intents.default()
intents.message_content = True
bot = Bot(command_prefix="!", intents=intents)

if __name__ == "__main__":
    load_dotenv()

    token = getenv("DISCORD_TOKEN", None)

    if token is None or not token.strip():
        raise ValueError("DISCORD_TOKEN environment variable not set")

    bot.run(token)
