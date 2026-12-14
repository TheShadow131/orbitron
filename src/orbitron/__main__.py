"""
Entry point module.

Provides the logic to initialize and run the program.
"""

from os import getenv

from discord import Intents
from discord.ext.commands import Bot
from dotenv import load_dotenv

intents = Intents.default()
intents.message_content = True
bot = Bot(command_prefix="!", intents=intents)


def main() -> None:
    """Entry point for the program."""
    load_dotenv()

    token = getenv("DISCORD_TOKEN", None)

    if token is None:
        raise ValueError("DISCORD_TOKEN environment variable is not set.")

    bot.run(token)


if __name__ == "__main__":
    main()
