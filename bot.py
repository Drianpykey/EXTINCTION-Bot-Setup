import os
import discord
from discord import app_commands

TOKEN = os.environ["DISCORD_TOKEN"]
GUILD_ID = 1572611846282809376
WELCOME_CHANNEL_ID = 1572618577356529734

WELCOME_MESSAGE = """# 🦖 WELCOME TO EXTINCTION — SOLO PLAYERS UNITED! ☠️

**Alone in the wild? Not anymore.**

Welcome to EXTINCTION, where solo survivors become a community, strangers become allies, and every player has a place.

🌿 **PLAY SOLO. SURVIVE TOGETHER.**

🦖 Find hunting partners and new friends.
🤝 Team up, form temporary groups and make memories.
🔥 Explore Evrima together, whatever your playstyle.
💚 New players, veterans, loners and explorers — everyone is welcome.

No pressure. No drama. No one left behind.

**You don't need a pack to belong here.**

☠️ **EXTINCTION — Where solo doesn't mean alone.**

*Survive together. Make your mark. Own the wild.*"""

intents = discord.Intents.none()
intents.guilds = True

class ExtinctionManager(discord.Client):
    def __init__(self):
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        guild = discord.Object(id=GUILD_ID)
        await self.tree.sync(guild=guild)

bot = ExtinctionManager()

@bot.event
async def on_ready():
    print(f"EXTINCTION Bot Setup online as {bot.user}. No automatic server changes are enabled.")

@bot.tree.command(
    name="replace_welcome",
    description="Replace the messages in the EXTINCTION welcome channel with the approved welcome post.",
    guild=discord.Object(id=GUILD_ID),
)
@app_commands.default_permissions(administrator=True)
@app_commands.checks.has_permissions(administrator=True)
async def replace_welcome(interaction: discord.Interaction):
    if interaction.guild_id != GUILD_ID:
        await interaction.response.send_message("This command is restricted to the configured EXTINCTION server.", ephemeral=True)
        return

    channel = interaction.guild.get_channel(WELCOME_CHANNEL_ID) if interaction.guild else None
    if channel is None or not isinstance(channel, discord.TextChannel):
        await interaction.response.send_message("The configured welcome channel could not be found. No changes were made.", ephemeral=True)
        return

    await interaction.response.defer(ephemeral=True, thinking=True)
    try:
        # This destructive action runs only when a server administrator explicitly invokes this command.
        await channel.purge(limit=None, bulk=False)
        await channel.send(WELCOME_MESSAGE)
        await interaction.followup.send("Welcome channel updated. No other channels or server settings were changed.", ephemeral=True)
    except discord.Forbidden:
        await interaction.followup.send("I need View Channel, Read Message History, Manage Messages and Send Messages in the welcome channel. No further action was taken.", ephemeral=True)
    except discord.HTTPException as exc:
        await interaction.followup.send(f"Discord returned an error: {exc}. Check the channel before trying again.", ephemeral=True)

@replace_welcome.error
async def replace_welcome_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.MissingPermissions):
        message = "Only a server administrator can use this command."
    else:
        message = "The command failed. No automatic changes will be made."
    if interaction.response.is_done():
        await interaction.followup.send(message, ephemeral=True)
    else:
        await interaction.response.send_message(message, ephemeral=True)

bot.run(TOKEN)
