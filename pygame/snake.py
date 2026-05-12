import pygame
import random

# 1. Inicializacija
pygame.init()

# Nustatymai
LANGAS_X = 600
LANGAS_Y = 400
BLOKO_DYDIS = 20
FPS = 10  # Žaidimo greitis

ekranas = pygame.display.set_mode((LANGAS_X, LANGAS_Y))
pygame.display.set_caption('Gyvatėlė')
laikrodis = pygame.time.Clock()

# Spalvos
JUODA = (0, 0, 0)
BALTA = (255, 255, 255)
RAUDONA = (213, 50, 80)
ZALIA = (0, 255, 0)

def zaidimas():
    veikia = True
    zaidimas_baigtas = False

    # Pradinė pozicija (ekrano centras)
    x = LANGAS_X / 2
    y = LANGAS_Y / 2

    # Judėjimo kryptis
    x_pokytis = 0
    y_pokytis = 0

    # Gyvatės kūnas
    gyvates_sarasas = []
    gyvates_ilgis = 1

    # Maistas (atsitiktinėje vietoje)
    maistas_x = round(random.randrange(0, LANGAS_X - BLOKO_DYDIS) / 20.0) * 20.0
    maistas_y = round(random.randrange(0, LANGAS_Y - BLOKO_DYDIS) / 20.0) * 20.0

    while veikia:

        while zaidimas_baigtas:
            ekranas.fill(JUODA)
            zinute = pygame.font.SysFont("arial", 25).render("Pralaimėjai! Q-Išeiti arba C-Žaisti vėl", True, RAUDONA)
            ekranas.blit(zinute, [LANGAS_X / 6, LANGAS_Y / 3])
            pygame.display.update()

            for ivykis in pygame.event.get():
                if ivykis.type == pygame.KEYDOWN:
                    if ivykis.key == pygame.K_q:
                        veikia = False
                        zaidimas_baigtas = False
                    if ivykis.key == pygame.K_c:
                        zaidimas()

        # Valdymas
        for ivykis in pygame.event.get():
            if ivykis.type == pygame.QUIT:
                veikia = False
            if ivykis.type == pygame.KEYDOWN:
                if ivykis.key == pygame.K_LEFT and x_pokytis == 0:
                    x_pokytis = -BLOKO_DYDIS
                    y_pokytis = 0
                elif ivykis.key == pygame.K_RIGHT and x_pokytis == 0:
                    x_pokytis = BLOKO_DYDIS
                    y_pokytis = 0
                elif ivykis.key == pygame.K_UP and y_pokytis == 0:
                    y_pokytis = -BLOKO_DYDIS
                    x_pokytis = 0
                elif ivykis.key == pygame.K_DOWN and y_pokytis == 0:
                    y_pokytis = BLOKO_DYDIS
                    x_pokytis = 0

        # Ar atsitrenkė į sieną?
        if x >= LANGAS_X or x < 0 or y >= LANGAS_Y or y < 0:
            zaidimas_baigtas = True

        x += x_pokytis
        y += y_pokytis
        ekranas.fill(JUODA)

        # Maisto piešimas
        pygame.draw.rect(ekranas, RAUDONA, [maistas_x, maistas_y, BLOKO_DYDIS, BLOKO_DYDIS])

        # Gyvatės galvos pridėjimas
        galva = [x, y]
        gyvates_sarasas.append(galva)

        # Uodegos nukirpimas (jei nepaaugo)
        if len(gyvates_sarasas) > gyvates_ilgis:
            del gyvates_sarasas[0]

        # Ar gyvatė atsitrenkė į save?
        for narys in gyvates_sarasas[:-1]:
            if narys == galva:
                zaidimas_baigtas = True

        # Gyvatės piešimas
        for narys in gyvates_sarasas:
            pygame.draw.rect(ekranas, ZALIA, [narys[0], narys[1], BLOKO_DYDIS, BLOKO_DYDIS])

        pygame.display.update()

        # Ar suvalgė maistą?
        if x == maistas_x and y == maistas_y:
            maistas_x = round(random.randrange(0, LANGAS_X - BLOKO_DYDIS) / 20.0) * 20.0
            maistas_y = round(random.randrange(0, LANGAS_Y - BLOKO_DYDIS) / 20.0) * 20.0
            gyvates_ilgis += 1

        laikrodis.tick(FPS)

    pygame.quit()

zaidimas()