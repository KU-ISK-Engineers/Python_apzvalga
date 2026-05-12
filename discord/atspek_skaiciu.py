# https://discord.com/developers/home

import discord
import random

# 1. Konfigūracija
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# Žaidimo kintamieji
slaptas_skaicius = None
zaidimas_vyksta = False

@client.event
async def on_ready():
    print(f'Botas {client.user} paruoštas žaidimui!')

@client.event
async def on_message(message):
    global slaptas_skaicius, zaidimas_vyksta

    # Neleidžiame botui reaguoti į savo žinutes
    if message.author == client.user:
        return

    turinys = message.content.lower()

    # 2. Žaidimo pradžia
    if turinys == '!spek':
        slaptas_skaicius = random.randint(1, 100)
        zaidimas_vyksta = True
        await message.add_reaction('🎮')
        await message.channel.send(f'Sugalvojau skaičių nuo 1 iki 100! {message.author.mention}, spėk!')
        return

    # 3. Spėjimo logika
    if zaidimas_vyksta and slaptas_skaicius and turinys.isdigit():
        spejimas = int(turinys)

        if spejimas < slaptas_skaicius:
            await message.add_reaction('⬆️')
            await message.channel.send('Daugiau!')
        elif spejimas > slaptas_skaicius:
            await message.add_reaction('⬇️')
            await message.channel.send('Mažiau!')
        else:
            await message.add_reaction('🎉')
            await message.channel.send(f'TEISINGAI! {message.author.mention} atspėjo skaičių **{slaptas_skaicius}**!')
            zaidimas_vyksta = False  # Žaidimas baigiasi

# 4. Tokeno įvedimas paleidžiant programą
boto_tokenas = input("Įveskite savo Discord Boto Tokeną: ")
client.run(boto_tokenas)