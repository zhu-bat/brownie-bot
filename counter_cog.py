from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import discord
from discord import app_commands
from discord.ext import commands
from discord.ext import commands

import math

from bot import BrownieBot


# U+2070, U+00B9, U+00B2, U+00B3, U+2074–U+2079
superscripts = {
    '0': "\u2070",
    '1': "\u00B9",
    '2': "\u00B2",
    '3': "\u00B3",
    '4': "\u2074",
    '5': "\u2075",
    '6': "\u2076",
    '7': "\u2077",
    '8': "\u2078",
    '9': "\u2079",
    '.': "\u00B7" 
}

class CounterCog(commands.Cog):
    def __init__(self, bot: BrownieBot):
        self.bot = bot

        self.bot.schedule_task(
            self.check_day,
            hour='10'
        )

    def get_days(self):
        day0 = datetime(2026, 12, 15, tzinfo=ZoneInfo("Australia/Brisbane"))
        now = datetime.now(tz=ZoneInfo("Australia/Brisbane"))
        return (now - day0) // timedelta(days=1)

    def get_brownies(self):
        day0 = datetime(2026, 12, 15, 22, tzinfo=ZoneInfo("Australia/Brisbane"))
        now = datetime.now(tz=ZoneInfo("Australia/Brisbane"))
        print(day0)
        print(now)
        return (now - day0) // timedelta(hours=12) + 1


    def get_cookies(self):
        day0 = datetime(2026, 12, 15, 10, tzinfo=ZoneInfo("Australia/Brisbane"))
        now = datetime.now(tz=ZoneInfo("Australia/Brisbane"))

        weeks = (now - day0) / timedelta(weeks=1)
        whole_weeks = int(weeks)

        print(weeks, whole_weeks)

        n = 2 * whole_weeks + 1 + (weeks - whole_weeks > 0.43)

        cookies = n // 4
        quarters = n % 4

        return cookies, quarters


    async def check_day(self):
        days = self.get_days
        if (days & (days-1) == 0):
            await self.celebrate()

    async def celebrate(self):
        days = self.get_days()
        await self.bot.send_message(f"HAPPY 2{"".join([superscripts[x] for x in str(int(math.log2(days)))])}!!!")

    @app_commands.command(name="stats", description="statesticles")
    async def stats(self, interaction: discord.Interaction):

        days = self.get_days()

        power = math.log2(days)

        if ((days & (days-1)) == 0):
            power = int(power)

        brownies = self.get_brownies()

        cookies, quarters = self.get_cookies()

        embed = discord.Embed(
            title="Statesticles",
            description="poo bum poo",
            color=discord.Color.orange(),
        )
        embed.add_field(name="No. days", value=f"2{"".join([superscripts[x] for x in str(round(power, 4))])}")
        embed.add_field(name="No. <:brownie:1583373873280196690> eaten", value=f"{brownies}")
        embed.add_field(name="No. <:whole_cookie:1583373382253027390> eaten", value=f"{cookies + 0.25*quarters}")
        embed.set_footer(text="Yummers")

        await interaction.response.send_message(embed=embed)

        # await interaction.response.send_message(f"No. days:                2{"".join([superscripts[x] for x in str(power)])}\n"
        #                                         + f"No. <:brownie:1583373873280196690> eaten:       {brownies}\n"
        #                                         + f"No. <:whole_cookie:1583373382253027390> eaten:       {cookies + 0.25*quarters}")
    
    @app_commands.command(name="days", description="Gets days as a power of 2.")
    async def days(self, interaction: discord.Interaction):

        days = self.get_days()

        power = math.log2(days)

        if ((days & (days-1)) == 0):
            power = int(power)

        await interaction.response.send_message(f"Total days: 2{"".join([superscripts[x] for x in str(round(power, 4))])}")
            

    async def send_brownies(self, n, interaction: discord.Interaction):
        message = "<:brownie:1583373873280196690>" * n
        await interaction.followup.send(message)


    @app_commands.command(name="brownies", description="Gets the number of brownies eaten.")
    async def brownies(self, interaction: discord.Interaction):

        brownies = self.get_brownies()

        await interaction.response.send_message(f"No. <:brownie:1583373873280196690> eaten: {brownies}")

        for i in range(brownies // 66):
           await self.send_brownies(66, interaction)

        await self.send_brownies(brownies % 66, interaction)

        

    @app_commands.command(name="cookies", description="Gets the number of cookies eaten.")
    async def cookies(self, interaction: discord.Interaction):

        cookies, quarters = self.get_cookies()

        await interaction.response.send_message(f"No. <:whole_cookie:1583373382253027390> eaten: {cookies + 0.25*quarters}")

        message = "<:whole_cookie:1583373382253027390>" * cookies

        emojis = ["", "<:quarter_cookie:1583373303278473246>", "<:half_cookie:1583373342520377478>", "<:three_quarter_cookie:1583373362586058853>"]

        message += emojis[quarters]

        
        await interaction.followup.send(message)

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

    