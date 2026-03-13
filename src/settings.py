import os
import pygame
from config import BASE_DIR
from src.state import GameState

CLOCK = pygame.time.Clock()
STATE = GameState()
pygame.mixer.init()
bg_sound = pygame.mixer.Sound(
    os.path.join(BASE_DIR, "assets", "sounds", "Back_music.mp3")
)
bg_sound.set_volume(0.1)
bg_sound.play(loops=-1)
BACKGROUND = pygame.image.load(
    os.path.join(BASE_DIR, "assets", "images", "BACKGROUND.png")
)
