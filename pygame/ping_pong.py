import pygame

# Inicializacija
pygame.init()
PLOTIS, ILGIS = 700, 500
ekranas = pygame.display.set_mode((PLOTIS, ILGIS))
laikrodis = pygame.time.Clock()

RAKETE_W, RAKETE_H = 10, 80
kamuolys = pygame.Rect(PLOTIS // 2, ILGIS // 2, 15, 15)
zaidejas1 = pygame.Rect(10, ILGIS // 2 - RAKETE_H // 2, RAKETE_W, RAKETE_H)
zaidejas2 = pygame.Rect(PLOTIS - 20, ILGIS // 2 - RAKETE_H // 2, RAKETE_W, RAKETE_H)

# Greičiai
k_greitis_x = 5
k_greitis_y = 5
r_greitis = 7

veikia = True
while veikia:
    for ivykis in pygame.event.get():
        if ivykis.type == pygame.QUIT:
            veikia = False

    # 1. Valdymas (W/S kairiam, Rodyklės dešiniam)
    klavisai = pygame.key.get_pressed()
    if klavisai[pygame.K_w] and zaidejas1.top > 0: zaidejas1.y -= r_greitis
    if klavisai[pygame.K_s] and zaidejas1.bottom < ILGIS: zaidejas1.y += r_greitis
    if klavisai[pygame.K_UP] and zaidejas2.top > 0: zaidejas2.y -= r_greitis
    if klavisai[pygame.K_DOWN] and zaidejas2.bottom < ILGIS: zaidejas2.y += r_greitis

    # 2. Kamuolio judėjimas
    kamuolys.x += k_greitis_x
    kamuolys.y += k_greitis_y

    # 3. Atšokimas nuo sienų (viršus/apačia)
    if kamuolys.top <= 0 or kamuolys.bottom >= ILGIS:
        k_greitis_y *= -1

    # 4. Atšokimas nuo raketčių
    if kamuolys.colliderect(zaidejas1) or kamuolys.colliderect(zaidejas2):
        k_greitis_x *= -1

    # 5. Taškų praradimas (per kairę arba dešinę)
    if kamuolys.left <= 0 or kamuolys.right >= PLOTIS:
        kamuolys.center = (PLOTIS // 2, ILGIS // 2)  # Grąžiname į centrą
        k_greitis_x *= -1

    # Piešimas
    ekranas.fill((30, 30, 30))
    pygame.draw.rect(ekranas, (200, 200, 200), zaidejas1)
    pygame.draw.rect(ekranas, (200, 200, 200), zaidejas2)
    pygame.draw.ellipse(ekranas, (255, 255, 255), kamuolys)
    pygame.draw.aaline(ekranas, (100, 100, 100), (PLOTIS // 2, 0), (PLOTIS // 2, ILGIS))

    pygame.display.flip()
    laikrodis.tick(60)

pygame.quit()