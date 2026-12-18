from datetime import datetime, timezone

import discord
from discord import app_commands
from discord.ext import commands

from bot import BrownieBot


class ReminderCog(commands.Cog):
    def __init__(self, bot: BrownieBot):
        self.bot = bot

        self.bot.schedule_task(
            self.remind_brownie,
            hour='10,22'
        )

        self.bot.schedule_task(
            self.remind_cookie,
            hour='10',
            day_of_week="tue,fri"
        )

    async def remind_brownie(self):
        """
        Twice daily, 10:00 and 22:00
        """
        await self.bot.send_message("<:brownie:1583373873280196690>")


    async def remind_cookie(self):
        """
        Tues and Fri, 10:00
        """
        await self.bot.send_message("<:quarter_cookie:1583373303278473246> (with food)")

async def setup(bot: BrownieBot):
    """
    Sets up the CoreCog and adds it to the bot.

    Args:
        bot (BrownieBot): The bot instance.
    """
    cog = ReminderCog(bot)
    await bot.add_cog(cog, guilds=bot.guilds)