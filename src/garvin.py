import discord
from config import DISCORD_BOT_TOKEN

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot is ready. His name is {client.user}.")

@client.event
async def on_message(message):
    print("message detected...")
    if message.author == client.user:
        return
    await message.channel.send("Hello, I'm Garvin!")

def run():
    client.run(DISCORD_BOT_TOKEN)