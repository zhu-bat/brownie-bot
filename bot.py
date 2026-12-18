import asyncio
import os
from datetime import datetime
from typing import Any, Callable
from dotenv import load_dotenv

import discord
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from discord.ext import commands


class BrownieBot(commands.Bot):
    """
    A custom Discord bot class.
    """

    OWNER_ID = 439007723942707200
    SERVER_ID = 1439153311256154175

    def __init__(self, *args: Any, **kwargs: Any):
        """
        Initialises the BrownieBot instance.
        """
        discord.VoiceClient.warn_nacl = False

        intents = discord.Intents.default()
        super().__init__(*args,
                         intents=intents,
                         command_prefix="!",
                         **kwargs)

        self.scheduler = AsyncIOScheduler()

        self.channel: discord.TextChannel | None = None

        self.logging_channel: discord.TextChannel | None = None

        self.reboot_time = None
        self.start_time = datetime.now()

        self.synced = False

    async def find_channel(self, server_id: str, channel_name: str):
        """
        Finds a channel by name.

        Args:
            server_id (str | int): The server ID or name.
            channel_name (str): The channel name.

        Returns:
            discord.TextChannel | None: The channel object.
        """
        if server_id is None:
            print(f"Server is not defined in environment variables")
            return None
        server = self.get_guild(int(server_id))
        if server is None:
            print(f"Unable to find server with id {str(server_id)}")
            return None

        channel = discord.utils.get(server.channels, name=channel_name)
        if isinstance(channel, discord.TextChannel):
            print(f"Found channel")
            return channel

        print(f"Could not find channel #{channel_name}")
        return None

    async def send_message(self, message: str, log: bool = False, *args, **kwargs) -> None:
        """
        Sends a message to a channel.

        Args:
            message (str): The message to send.
            log (bool, optional): Whether to send to logging channel instead. Defaults to False.
        """
        if not log and self.channel:
            await self.channel.send(message, *args, **kwargs)
        elif log and self.logging_channel:
            await self.logging_channel.send(message, *args, **kwargs)
        else:
            print(f"Could not find required channel to send a message")
            if not log:
                await self.send_message(f"Could not find required channel to send a message",
                                        log=True)

    async def on_ready(self) -> None:
        """
        Event handler for when the bot is ready.
        Sets up logging, finds servers and channels, and syncs commands.
        """
        if not self.synced:
            self.scheduler.start()

            await self.tree.sync()
            for server in self.guilds:
                await self.tree.sync(guild=discord.Object(id=server.id))
                print("- " + server.name)

            self.reboot_time = datetime.now().timestamp()

            self.channel = await self.find_channel(os.environ.get('SERVER'),
                                        os.environ.get('CHANNEL'))

            self.logging_channel = await self.find_channel(os.environ.get('SERVER'),
                                        os.environ.get('LOGGING_CHANNEL'))

            self.synced = True
        print("Ready!")

    async def on_app_command_completion(self, interaction, command):
        """
        Event handler for when an application command is completed.

        Args:
            interaction (discord.Interaction): The interaction that triggered the command.
            command (discord.ApplicationCommand): The command that was completed.
        """
        print(f"User '{interaction.user.name}' "
                    f"used command '{command.name}' "
                    f"in guild '{interaction.guild.name}'")

    def schedule_task(self, func: Callable, *args: Any, **kwargs: Any):
        """
        Schedule a function to be run at a later time. A wrapper for apscheduler add_job.

        Args:
            func (Callable): The function to schedule.
            *args (Any): Variable length argument list.
            **kwargs (Any): Arbitrary keyword arguments.
        """
        self.scheduler.add_job(func,
                               trigger="cron",
                               timezone="Australia/Brisbane",
                               misfire_grace_time=599,
                               coalesce=True,
                               max_instances=1,
                               *args,
                               **kwargs)


cogs = [
    "core_cog",
    "reminder_cog",
    "counter_cog"
]


async def run_the_bot(token) -> None:
    """
    Runs the bot.

    Args:
        token (str): The token to authenticate the bot.
    """
    bot = BrownieBot()

    print("Loading cogs")
    for cog in cogs:
        await bot.load_extension(cog)
        print(f"- {cog}")
    print("Loaded all cogs!")

    await bot.start(token)


if __name__ == "__main__":
    load_dotenv()
    TOKEN = os.getenv("DISCORD_TOKEN")
    asyncio.run(run_the_bot(TOKEN))
