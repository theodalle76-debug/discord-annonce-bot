import discord
from discord.ext import commands
from discord import app_commands

import os

TOKEN = os.getenv("DISCORD_TOKEN")

bot = commands.Bot(
    command_prefix="!",
    intents=discord.Intents.default()
)

class PingChoice(app_commands.Choice[str]):
    pass

@bot.event
async def on_ready():
    await bot.tree.sync()
    print("Bot prêt")

@bot.tree.command(name="annonce")
@app_commands.choices(pingtype=[
    app_commands.Choice(name="Aucun", value="none"),
    app_commands.Choice(name="@everyone", value="everyone")
])
async def annonce(
    interaction: discord.Interaction,
    texte: str,
    pingtype: app_commands.Choice[str] = None,
    user: discord.Member = None,
    image: str = None
):

    embed = discord.Embed(
        description=texte,
        color=0xffff00
    )

    if image:
        embed.set_image(url=image)

    content = None

    if pingtype and pingtype.value == "everyone":
        content = "@everyone"

    elif user:
        content = user.mention

    await interaction.response.send_message(
        "Annonce envoyée ✅",
        ephemeral=True
    )

    await interaction.channel.send(
        content=content,
        embed=embed,
        allowed_mentions=discord.AllowedMentions(
            everyone=True,
            users=True
        )
    )

bot.run(TOKEN)