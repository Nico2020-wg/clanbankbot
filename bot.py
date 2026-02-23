import discord
from discord.ext import commands
from discord import app_commands
import json
import os
import os
TOKEN = os.getenv("MTQ3NTU2OTU0ODMwMzQwMTAwMA.GZKroR.374XafRMnF4aPAIPD6bPU31zwkFV2WCZriyi38")



DATA_FILE = "bank.json"
GUILD_ID = 1439014181256036435

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# -----------------------------
# Datenbank
# -----------------------------

def load_bank():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump({"clanbank": 0}, f)
        return {"clanbank": 0}
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return {"clanbank": 0}

def save_bank(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

bank = load_bank()

# -----------------------------
# Bot Ready
# -----------------------------

@bot.event
async def on_ready():
    guild = discord.Object(id=GUILD_ID)
    bot.tree.copy_global_to(guild=guild)
    synced = await bot.tree.sync(guild=guild)

    print(f"Commands synchronisiert: {len(synced)}")
    print(f"Eingeloggt als {bot.user}")

# -----------------------------
# Commands
# -----------------------------

@bot.tree.command(name="bank", description="Zeigt den aktuellen Stand der Clanbank")
async def bankstand(interaction: discord.Interaction):
    bank.setdefault("clanbank", 0)

    await interaction.response.send_message(
        f"Aktueller Clanbank Stand: {bank['clanbank']} Coins"
    )

@bot.tree.command(name="einzahlen", description="Coins in die Clanbank einzahlen")
@app_commands.describe(amount="Betrag")
async def einzahlen(interaction: discord.Interaction, amount: int):

    if amount <= 0:
        return await interaction.response.send_message("Ungültiger Betrag.")

    bank.setdefault("clanbank", 0)
    bank["clanbank"] += amount
    save_bank(bank)

    await interaction.response.send_message(
        f"{interaction.user.display_name} hat {amount} Coins in die Clanbank eingezahlt."
    )

@bot.tree.command(name="abheben", description="Coins aus der Clanbank abheben")
@app_commands.describe(amount="Betrag")
async def abheben(interaction: discord.Interaction, amount: int):

    bank.setdefault("clanbank", 0)

    if amount <= 0:
        return await interaction.response.send_message("Ungültiger Betrag.")

    if bank["clanbank"] < amount:
        return await interaction.response.send_message("Nicht genügend Coins in der Clanbank.")

    bank["clanbank"] -= amount
    save_bank(bank)

    await interaction.response.send_message(
        f"{interaction.user.display_name} hat {amount} Coins aus der Clanbank abgehoben."
    )

# -----------------------------
# Start
# -----------------------------

bot.run(TOKEN)