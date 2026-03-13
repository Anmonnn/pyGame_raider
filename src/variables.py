import os
import pygame
from config import BASE_DIR, H_WINDOW, W_WINDOW

pygame.font.init()
# pygame.display.init()

# Ниже заработало, мб только
# pygame.init()
# pygame.display.set_mode((300, 300))

# -- STRUCTURES --
village_img = pygame.image.load(
    os.path.join(BASE_DIR, "assets", "images", "village.png")
)
village_img = pygame.transform.scale(village_img, (50, 50))
village_name = pygame.font.Font(
    os.path.join(BASE_DIR, "assets", "fonts", "PlaywriteNO-Regular.ttf"), 20
)
village_stat = pygame.font.Font(
    os.path.join(BASE_DIR, "assets", "fonts", "PlaywriteNO-Regular.ttf"), 12
)
camp_img = pygame.image.load(os.path.join(BASE_DIR, "assets", "images", "camp.png"))
camp_img = pygame.transform.scale(camp_img, (50, 50))
people_img = pygame.image.load(os.path.join(BASE_DIR, "assets", "images", "people.png"))
people_img = pygame.transform.scale(people_img, (20, 20))
prisoner_img = pygame.image.load(
    os.path.join(BASE_DIR, "assets", "images", "prisoner.png")
)
# .convert_alpha()
prisoner_img = pygame.transform.scale(prisoner_img, (20, 20))
power_img = pygame.image.load(os.path.join(BASE_DIR, "assets", "images", "power.png"))
power_img = pygame.transform.scale(power_img, (20, 20))
flame_img = pygame.image.load(os.path.join(BASE_DIR, "assets", "images", "flame.png"))
flame_img = pygame.transform.scale(flame_img, (40, 40))


# -- PERSONS --
player_img = pygame.image.load(
    os.path.join(BASE_DIR, "assets", "images", "persons", "player", "player.png")
)
player_img = pygame.transform.scale(player_img, (35, 35))
infantry_img = pygame.image.load(
    os.path.join(BASE_DIR, "assets", "images", "persons", "infantry", "infantry.png")
)
infantry_img = pygame.transform.scale(infantry_img, (35, 35))
archer_img = pygame.image.load(
    os.path.join(BASE_DIR, "assets", "images", "persons", "archer", "archer.png")
)
archer_img = pygame.transform.scale(archer_img, (35, 35))
arrow_img = pygame.image.load(
    os.path.join(BASE_DIR, "assets", "images", "persons", "archer", "arrow.png")
)
arrow_img = pygame.transform.scale(arrow_img, (15, 15))

cavalery_img = pygame.image.load(
    os.path.join(BASE_DIR, "assets", "images", "persons", "cavalery", "cavalery.png")
)
cavalery_img = pygame.transform.scale(cavalery_img, (35, 35))

# -- MENU --
menu_text = pygame.font.Font(
    os.path.join(BASE_DIR, "assets", "fonts", "Roboto-Regular.ttf"), 40
)
start_menu_text = menu_text.render("Start", True, ("green"))
start_menu_rect = start_menu_text.get_rect(center=(W_WINDOW // 2, H_WINDOW // 2))
exit_menu_text = menu_text.render("Exit", True, ("red"))
exit_menu_rect = exit_menu_text.get_rect(
    center=(
        (W_WINDOW) // 2,
        (H_WINDOW + 200) // 2,
    )
)
restart_menu_text = menu_text.render("Restart", True, ("green"))
restart_menu_rect = restart_menu_text.get_rect(
    center=(
        (W_WINDOW) // 2,
        (H_WINDOW) // 2,
    )
)


menu_result_text = pygame.font.Font(
    os.path.join(BASE_DIR, "assets", "fonts", "Roboto-Regular.ttf"), 120
)

victory_text = menu_result_text.render("You are winner!", True, ("green"))
victory_rect = victory_text.get_rect(
    center=(
        (W_WINDOW) // 2,
        (H_WINDOW - 200) // 2,
    )
)

defeat_text = menu_result_text.render("You are defeated!", True, ("red"))
defeat_rect = defeat_text.get_rect(
    center=(
        (W_WINDOW) // 2,
        (H_WINDOW - 200) // 2,
    )
)
