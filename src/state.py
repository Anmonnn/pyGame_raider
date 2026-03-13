from enum import Enum
from typing import Union

from src.units.persons import Archers, BasePerson, Cavalery, Infantry, Player
from src.units.structures import RaidersCamp, Village

RAIDERS_START_X = 350
RAIDERS_START_Y = 550


class GameResult(Enum):
    ONGOING = 0
    VICTORY = 1
    DEFEAT = 2


class GameState:
    def __init__(self) -> None:
        self.running = True
        self.gameplay = False

        self.restartGame()

    def restartGame(self):
        self.is_victory = False
        self.result = GameResult.ONGOING
        self.player = Player(
            x=RAIDERS_START_X, y=RAIDERS_START_Y, power=10, prisoners=0
        )
        self.raiders_camp = RaidersCamp(x=RAIDERS_START_X, y=RAIDERS_START_Y)
        self.defender_list: list[Union[Archers, Cavalery, Infantry, BasePerson]] = []
        self.village_list = [
            Village(x=200, y=200, name="First"),
            Village(x=800, y=700, name="Second"),
            Village(x=1000, y=300, name="Third"),
        ]

    def game_result(self):
        if self.player.power <= 0:
            self.gameplay = False
            self.is_victory = False
            self.result = GameResult.DEFEAT
        elif all(village.in_flame for village in self.village_list):
            self.gameplay = False
            self.is_victory = True
            self.result = GameResult.VICTORY
