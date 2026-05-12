import pygame

pygame.init()
ekranas = pygame.display.set_mode((640, 480))
laikrodis = pygame.time.Clock()
veikia = True

# Pagrindinis žaidimo ciklas
while veikia:
    for ivykis in pygame.event.get():
        if ivykis.type == pygame.QUIT:
            veikia = False

    # --- Logika ir piešimas
    ekranas.fill("azure")  # Fono spalva
    pygame.draw.circle(ekranas, "red", (320, 240), 40)

    # Atnaujiname ekraną
    pygame.display.flip()

    # 60 FPS
    laikrodis.tick(60)

pygame.quit()