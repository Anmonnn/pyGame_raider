import pygame
from src.settings import (
    BACKGROUND,
    CLOCK,
    STATE,
)
from src.state import GameResult
from src.units.persons import Arrow
from .variables import (
    start_menu_text,
    start_menu_rect,
    exit_menu_text,
    exit_menu_rect,
    restart_menu_text,
    restart_menu_rect,
    victory_text,
    victory_rect,
    defeat_text,
    defeat_rect,
)


def game_logic(screen: pygame.Surface):
    screen.fill("green")
    CLOCK.tick(60)
    screen.blit(BACKGROUND, (0, 0))
    screen.blit(BACKGROUND, (BACKGROUND.get_width(), 0))
    screen.blit(BACKGROUND, (BACKGROUND.get_width() * 2, 0))
    screen.blit(BACKGROUND, (0, BACKGROUND.get_height()))
    screen.blit(BACKGROUND, (BACKGROUND.get_width(), BACKGROUND.get_height()))
    screen.blit(BACKGROUND, (BACKGROUND.get_width() * 2, BACKGROUND.get_height()))

    # print([d for d in STATE.defender_list if isinstance(d, Arrow)])

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        STATE.player.position_x -= STATE.player.speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        STATE.player.position_x += STATE.player.speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        STATE.player.position_y -= STATE.player.speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        STATE.player.position_y += STATE.player.speed

    STATE.raiders_camp.draw(screen, STATE.player)
    for village in STATE.village_list:
        village.draw(screen, STATE.player)

    for defender in STATE.defender_list:
        if isinstance(defender, Arrow):
            current_time = pygame.time.get_ticks()
            if current_time - defender.time_of_live > 20000:
                STATE.defender_list.remove(defender)
            defender.move()
            defender.draw(screen, STATE.player, STATE.defender_list)
            continue

        defender.move((STATE.player.position_x, STATE.player.position_y))
        defender.draw(screen, STATE.player, STATE.defender_list)

    STATE.player.draw(screen)


def menu(screen: pygame.Surface):
    screen.fill("#ffeba8")
    screen.blit(
        exit_menu_text,
        exit_menu_rect,
    )

    if STATE.result == GameResult.ONGOING:
        screen.blit(
            start_menu_text,
            start_menu_rect,
        )

    elif STATE.result == GameResult.VICTORY:
        screen.blit(
            restart_menu_text,
            restart_menu_rect,
        )
        screen.blit(
            victory_text,
            victory_rect,
        )

    elif STATE.result == GameResult.DEFEAT:
        screen.blit(
            restart_menu_text,
            restart_menu_rect,
        )
        screen.blit(
            defeat_text,
            defeat_rect,
        )

    mouse = pygame.mouse.get_pos()
    if start_menu_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
        STATE.restartGame()
        STATE.gameplay = True

    if exit_menu_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
        STATE.running = False
