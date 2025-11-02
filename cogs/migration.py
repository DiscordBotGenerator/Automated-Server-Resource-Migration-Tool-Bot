import discord
from discord.ext import commands

class Migration(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='list_channels')
    async def list_channels(self, ctx):
        """Lists all text channels in the current server."""
        channel_list = []
        for channel in ctx.guild.text_channels:
            channel_list.append(f'{channel.name} (ID: {channel.id})')
        
        if not channel_list:
            await ctx.send('No text channels found in this server.')
            return
        
        embed = discord.Embed(title='Text Channels', description='\n'.join(channel_list), color=0x00ff00)
        await ctx.send(embed=embed)

    @commands.command(name='check_role')
    async def check_role(self, ctx, role: discord.Role):
        """Checks if a specific role exists in the server."""
        await ctx.send(f'Role name: {role.name}\nRole ID: {role.id}\nRole color: {role.color}')


async def setup(bot):
    await bot.add_cog(Migration(bot))
