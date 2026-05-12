# https://discord.com/developers/home

import discord
import httpx  # Naudojame httpx vietoj aiohttp

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.lower() == '!suo':
        # Naudojame httpx.AsyncClient() asinkroninei užklausai
        async with httpx.AsyncClient() as session:
            try:
                resp = await session.get('https://dog.ceo/api/breeds/image/random')

                # httpx leidžia lengvai patikrinti statusą ir gauti JSON
                if resp.status_code == 200:
                    duomenys = resp.json()
                    nuotraukos_url = duomenys['message']

                    embed = discord.Embed(title="Štai tavo šuniukas! 🐶", color=0x3498db)
                    embed.set_image(url=nuotraukos_url)
                    await message.channel.send(embed=embed)
                else:
                    await message.channel.send("Serveris nepasiekiamas.")
            except Exception as e:
                print(f"Klaida: {e}")
                await message.channel.send("Įvyko techninė klaida.")


tokenas = input("Įveskite savo Discord Boto Tokeną: ")
client.run(tokenas)