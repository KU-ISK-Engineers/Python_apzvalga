from PIL import Image, ImageDraw, ImageFont, ImageFilter

# nuotraukos: https://picsum.photos/1920/1080

def apdoroti_nuotrauka(nuotraukos_kelias, tekstas, issaugota_nuotrauka):
    with Image.open(nuotraukos_kelias) as img:
        # Konvertuojame į RGB (jei tai PNG su permatomumu)
        img = img.convert("RGB")

        # 2. Keičiame dydį (pvz., padarome "Instagram" formatą 1080x1080)
        # Išlaikome proporcijas apkirpdami (crop)
        width, height = img.size
        side = min(width, height)
        left = (width - side) / 2
        top = (height - side) / 2
        img = img.crop((left, top, left + side, top + side))
        img = img.resize((1080, 1080), Image.LANCZOS)

        # 3. Uždedame filtrą (pvz., kad atrodytų švelniau)
        img = img.filter(ImageFilter.DETAIL)

        # 4. Uždedame "parašą" (tekstą)
        draw = ImageDraw.Draw(img)
        # Pabandom uždėti tekstą kampe
        # Pastaba: jei nori lietuviškų raidžių, nurodyk kelią į font failą (pvz. arial.ttf)
        try:
            font = ImageFont.truetype("arial.ttf", 60)
        except:
            font = ImageFont.load_default()

        draw.text((600, 1000), tekstas, fill=(255, 255, 255, 128), font=font)

        # 5. Išsaugome rezultata
        img.save(issaugota_nuotrauka, "JPEG", quality=90)
        print("Nuotrauka paruošta!")

# Naudojimas
apdoroti_nuotrauka("test1.jpg", "© Jonas 2024", "test1_keista.jpg")
apdoroti_nuotrauka("test2.jpg", "© Petras 2024", "test2_keista.jpg")
apdoroti_nuotrauka("test3.jpg", "© Stasys 2024", "test3_keista.jpg")
