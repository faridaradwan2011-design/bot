import discord
from discord.ext import commands
from discord import app_commands

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

GUILD_ID = 1400322920936505447

class Queue(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="queue", description="Add a user to the waitlist with price and status")
    @app_commands.describe(
        user="The user who bought",
        price="The price they paid",
        status="The current status"
    )
    @app_commands.choices(status=[
        app_commands.Choice(name="Viewed", value="Viewed"),
        app_commands.Choice(name="In Process", value="In Process"),
        app_commands.Choice(name="Completed", value="Completed"),
        app_commands.Choice(name="Cancelled", value="Cancelled"),
    ])
    async def queue(self, interaction: discord.Interaction, user: discord.User, price: str, status: app_commands.Choice[str]):

        embed = discord.Embed(
            description=(
                "_ _\n"
                "✄    ˚ <a:01_summer_beachball:1400340877942980741>   ◇ **__waitlist!__**\n"
                "﹒ — — — ✦ — — — ﹒\n"
                f"> ﹒  <a:02_watermelon:1400341376788463709>   ➳ {user.mention}\n"
                f"> ✿   ⁺  <a:KirbyFloat:1400334727105482824>  bought :\n"
                f"> ﹒ 　<a:02b_flower:1400336261855838260>   ➳ price : {price}\n"
                f"> ✿   ⁺   <a:05_blue_flower:1400336288426754109>  status : {status.value}\n"
                "﹒ — — — ✦ — — — ﹒\n"
                "_ _"
            ),
            color=discord.Color.pink()
        )

        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Queue(bot))