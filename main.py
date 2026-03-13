import os

# Закоментить если не чекаешь в контейнере
os.environ["SDL_AUDIODRIVER"] = "dummy"
# Это что б контейнер не дропался из-за отсутствия звуковых выводов,
if "XDG_RUNTIME_DIR" not in os.environ:
    runtime_dir = f"/tmp/runtime-{os.getuid()}"
    os.environ["XDG_RUNTIME_DIR"] = runtime_dir
    os.makedirs(runtime_dir, exist_ok=True)

import pygame
from config import H_WINDOW, W_WINDOW
from src.logic import game_logic, menu
from src.settings import STATE
from src.units.persons import Archers


pygame.init()

screen = pygame.display.set_mode((W_WINDOW, H_WINDOW))
pygame.display.set_caption("Raider")

EVERY_SECOND_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(EVERY_SECOND_EVENT, 1000)


while STATE.running:
    pygame.display.flip()

    if STATE.gameplay:
        game_logic(screen)
    else:
        menu(screen)

    STATE.game_result()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            STATE.running = False

        if event.type == EVERY_SECOND_EVENT:

            STATE.raiders_camp.recruitment()
            for village in STATE.village_list:
                village.recruitment()

            for village in STATE.village_list:
                person = village.spawnPerson()
                if person:
                    STATE.defender_list.append(person)

            for defender in STATE.defender_list:
                if isinstance(defender, Archers):
                    arrow = defender.spawnArrow(STATE.player)
                    if arrow:
                        STATE.defender_list.append(arrow)
