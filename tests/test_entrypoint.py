"""Tests for the package entry point."""

import os
import runpy
import unittest
from unittest.mock import patch


class EntryPointTests(unittest.TestCase):
    """Verify bot startup without connecting to Discord."""

    def test_runs_bot_with_token(self) -> None:
        """Pass the configured token to the bot."""
        with (
            patch.dict(os.environ, {"DISCORD_TOKEN": "test-token"}),
            patch("dotenv.load_dotenv") as load_dotenv,
            patch("discord.ext.commands.Bot.run") as run,
        ):
            runpy.run_module("orbitron", run_name="__main__")

        load_dotenv.assert_called_once_with()
        run.assert_called_once_with("test-token")

    def test_missing_token_raises_error(self) -> None:
        """Reject missing configuration without starting the bot."""
        with (
            patch.dict(os.environ),
            patch("dotenv.load_dotenv"),
            patch("discord.ext.commands.Bot.run") as run,
        ):
            os.environ.pop("DISCORD_TOKEN", None)
            with self.assertRaisesRegex(ValueError, "DISCORD_TOKEN"):
                runpy.run_module("orbitron", run_name="__main__")

        run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
