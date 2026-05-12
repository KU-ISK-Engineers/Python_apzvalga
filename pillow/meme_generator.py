import requests
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import pathlib

def sukurti_mema(virsutinis_tekstas, apatinis_tekstas, nuotrauka, isvesties_failas="meme.jpg"):
    img = nuotrauka.convert("RGB")
    plotis, aukstis = img.size

    # 1. Rėmeliai
    remelio_aukstis = int(aukstis * 0.15)
    naujas_aukstis = aukstis + (remelio_aukstis * 2)

    memo_img = Image.new("RGB", (plotis, naujas_aukstis), color="black")
    memo_img.paste(img, (0, remelio_aukstis))

    draw = ImageDraw.Draw(memo_img)

    # 2. Šriftas
    srifto_dydis = int(remelio_aukstis * 0.4)
    try:
        font = ImageFont.truetype("arial.ttf", srifto_dydis)
    except:
        font = ImageFont.load_default()

    def nupiesti_teksta(tekstas, y_pozicija):
        bbox = draw.textbbox((0, 0), tekstas, font=font)
        t_plotis = bbox[2] - bbox[0]
        x = (plotis - t_plotis) / 2
        draw.text((x - 130, y_pozicija), tekstas.upper(), fill="white", font=font)

    # 3. Tekstas
    nupiesti_teksta(virsutinis_tekstas, (remelio_aukstis - srifto_dydis) / 2)
    nupiesti_teksta(apatinis_tekstas, naujas_aukstis - remelio_aukstis + (remelio_aukstis - srifto_dydis) / 2)

    # 4. Rezultatas
    memo_img.save(isvesties_failas)


# Iš visų nuotraukų padaryti memą
for file in pathlib.Path().glob("*.jpg"):
    sukurti_mema(
        "Kam atlikti darbą rankiniu būdu per pusvalandį",
        "Kai gali jį automatizuoti per dieną",
        Image.open(file),
        f"memas_{file.stem}.jpg"
    )

# Atsitiktinė nuotrauka
url = "https://picsum.photos/800/600"
nuotraukos_duomenys = requests.get(url).content

# Kviečiame funkciją, automatiškai atidarydami BytesIO
sukurti_mema(
    "Kai paleidau Python skriptą",
    "Ir jis suveikė iš pirmo karto",
    Image.open(BytesIO(nuotraukos_duomenys)),
    "random_meme.jpg"
)
