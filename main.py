import discord
from discord.ext import commands
import os
import asyncio
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')

# Create cogs directory if it doesn't exist
if not os.path.exists('./cogs'):
    os.makedirs('./cogs')


class MigrationBot(commands.Bot):
    def __init__(self, *args, **kwargs):
        super().__init__(command_prefix=commands.when_mentioned_or('!'), *args, **kwargs)
        self.initial_extensions = ['cogs.migration']  # Load cogs here

    async def setup_hook(self) -> None:
        for extension in self.initial_extensions:
            try:
                await self.load_extension(extension)
                print(f'Loaded extension {extension}')
            except Exception as e:
                print(f'Failed to load extension {extension}.', e)


    async def on_ready(self):
        print(f'Logged in as {self.user} (ID: {self.user.id})')
        print('------')


bot = MigrationBot(intents=discord.Intents.all())


if __name__ == '__main__':
    bot.run(DISCORD_TOKEN)
