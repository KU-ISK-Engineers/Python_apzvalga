# https://discord.com/developers/home

import discord

token = input("Ivesti Discord BOT token: ")

# 1. Leidimai (Intents)
intents = discord.Intents.default()
intents.message_content = True  # Būtina, kad botas matytų žinutės tekstą

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Botas {client.user} sėkmingai paleistas!')

@client.event
async def on_message(message: discord.Message):
    # SVARBU: Botas neturi atsakyti į savo paties žinutes
    if message.author == client.user:
        return

    if message.content.startswith('ping'):
        await message.channel.send('Pong! 🏓')

    if 'labas' in message.content.lower():
        await message.channel.send(f'Sveikas, {message.author.display_name}!')
        await message.add_reaction('👋')

client.run(token)
