from datetime import datetime, timedelta

import discord
from discord import app_commands
from discord.ext import commands
from discord.ext import commands

from bot import BrownieBot

class CounterCog(commands.Cog):
    def __init__(self, bot: BrownieBot):
        self.bot = bot


    # @app_commands.command(name="days", description="Gets days as a power of 2.")
    # async def days(self, interaction: discord.Interaction):
    #     day0 = datetime(2026, 12, 15, 22)
    #     now = datetime.now()

    #     time = (now - day0).total_days()

    @app_commands.command(name="brownies", description="Gets the number of brownies eaten.")
    async def brownies(self, interaction: discord.Interaction):
        day0 = datetime(2026, 12, 15, 22)
        now = datetime.now()

        brownies = (now - day0) // timedelta(hours=12) + 1

        message = "<:brownie:1583373873280196690>" * brownies
        await interaction.response.send_message(message)


    @app_commands.command(name="cookies", description="Gets the number of cookies eaten.")
    async def cookies(self, interaction: discord.Interaction):
        day0 = datetime(2026, 12, 15, 10)
        now = datetime.now()

        weeks = (now - day0) / timedelta(weeks=1)
        whole_weeks = int(weeks)

        print(weeks, whole_weeks)

        n = 2 * whole_weeks + 1 + (weeks - whole_weeks > 0.43)

        cookies = n // 4

        quarters = n % 4

        message = "<:whole_cookie:1583373382253027390>" * cookies

        emojis = ["", "<:quarter_cookie:1583373303278473246>", "<:half_cookie:1583373342520377478>", "<:three_quarter_cookie:1583373362586058853>"]

        message += emojis[quarters]

        await interaction.response.send_message(message)

    # async def powers(self):
    #     day0 = datetime(2026, 12, 15, 22)
    #     now = datetime.now()
        
    #     brownies = (now - day0) // timedelta(hours=12)


async def setup(bot: BrownieBot):
    """
    Sets up the ReminderCog and adds it to the bot.

    Args:
        bot (BrownieBot): The bot instance.
    """
    cog = CounterCog(bot)
    await bot.add_cog(cog, guilds=bot.guilds)

    