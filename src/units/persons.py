from abc import ABC, abstractmethod
import math
from typing import Tuple, Union
import pygame
from ..variables import (
    village_img,
    village_name,
    village_stat,
    power_img,
    people_img,
    camp_img,
    prisoner_img,
    player_img,
    infantry_img,
    archer_img,
    cavalery_img,
    arrow_img,
)

# class Defenders:
#     def __init__(self) -> None:
#         pass

#     # def move(self, target: Tuple[int, int] | pygame.Rect):
#     #     // logic


class BasePerson(ABC):
    def __init__(self, x: float, y: float, power: int) -> None:
        self.position_x = x
        self.position_y = y
        self.power = power

    # Перенести мб в другой доп класс Defenders
    def touch(
        self,
        player: "Player",
        defenders: list[Union["Archers", "Cavalery", "Infantry", "BasePerson"]],
    ):
        if player.rect.colliderect(self.rect):
            player.power -= self.power
            self.power = 0

            if self.power <= 0:
                defenders.remove(self)

    # Перенести мб в другой доп класс Defenders
    def move(self, target: Tuple[float, float]):  # | pygame.Rect
        distance_x = target[0] - self.position_x
        distance_y = target[1] - self.position_y
        distance = math.hypot(distance_x, distance_y)

        if distance == 0:
            return

        dx = distance_x / distance
        dy = distance_y / distance

        self.position_x += dx * self.speed
        self.position_y += dy * self.speed

    @property
    @abstractmethod
    def speed(self) -> int:
        """Обязательно задано во всех классах"""
        pass

    @property
    @abstractmethod
    def model(self) -> pygame.Surface:
        pass

    @property
    def rect(self):
        return self.model.get_rect(topleft=(self.position_x, self.position_y))

    def draw(
        self,
        screen: pygame.Surface,
        player: "Player",
        defenders: list[Union["Archers", "Cavalery", "Infantry", "BasePerson"]],
    ) -> None:
        screen.blit(self.model, self.rect)
        power_text = village_stat.render(f"{self.power}", True, ("Blue"))
        screen.blit(power_text, (self.position_x + 25, self.position_y - 25))
        screen.blit(power_img, (self.position_x, self.position_y - 25))

        self.touch(player, defenders)


class Infantry(BasePerson):
    _model = infantry_img

    def __init__(self, x: float, y: float, power: int) -> None:
        super().__init__(x, y, power)

    @property
    def speed(self):
        return 0.90

    @property
    def model(self):
        return self._model


class Cavalery(BasePerson):
    _model = cavalery_img

    def __init__(self, x: float, y: float, power: int) -> None:
        super().__init__(x, y, power)

    @property
    def speed(self):
        return 1.5

    @property
    def model(self):
        return self._model


class Archers(BasePerson):
    _model = archer_img

    def __init__(self, x: float, y: float, power: int) -> None:
        super().__init__(x, y, power)
        self.is_can_shot = False
        self.shot_start_time = pygame.time.get_ticks()
        self.shot_duration = 5000

    @property
    def speed(self):
        return 0.5

    @property
    def model(self):
        return self._model

    def spawnArrow(self, player: "Player"):
        now = pygame.time.get_ticks()
        if not self.is_can_shot and now - self.shot_start_time >= self.shot_duration:
            self.is_can_shot = True

        if self.is_can_shot:
            self.shot_start_time = now
            self.is_can_shot = False
            return Arrow(
                self.position_x, self.position_y, (player.position_x, player.position_y)
            )


class Arrow(BasePerson):
    _model = arrow_img

    def __init__(self, x: float, y: float, target: Tuple[float, float]) -> None:
        super().__init__(x, y, power=1)
        self.target = target
        self.time_of_live = pygame.time.get_ticks()

        self.dir_x = 0
        self.dir_y = 0
        self.fixed_vector = False  # Флаг, что вектор уже зафиксирован

    @property
    def speed(self):
        return 2

    @property
    def model(self):
        return self._model

    def draw(
        self,
        screen: pygame.Surface,
        player: "Player",
        defenders: list[Archers | Cavalery | Infantry | BasePerson],
    ) -> None:
        angle = -math.degrees(math.atan2(self.dir_y, self.dir_x)) + 270
        rotated_image = pygame.transform.rotate(self._model, angle)
        rotated_rect = rotated_image.get_rect(center=(self.position_x, self.position_y))
        screen.blit(rotated_image, rotated_rect.topleft)
        self.touch(player, defenders)

    def move(self):
        # Сделать что бы стрела летела прямо по текущему вектору направления
        if self.target and not self.fixed_vector:
            distance_x = self.target[0] - self.position_x
            distance_y = self.target[1] - self.position_y
            distance = math.hypot(distance_x, distance_y)

            if distance != 0:
                self.dir_x = distance_x / distance
                self.dir_y = distance_y / distance
            self.fixed_vector = True  # Вектор зафиксирован
            self.target = ()  # Цель теперь пустая

        self.position_x += self.dir_x * self.speed
        self.position_y += self.dir_y * self.speed


class Player(BasePerson):
    _model = player_img

    def __init__(self, x: float, y: float, power: int, prisoners: int) -> None:
        super().__init__(x, y, power)
        self.prisoners = prisoners

    @property
    def speed(self):
        return 1

    @property
    def model(self):
        return self._model

    def draw(self, screen: pygame.Surface) -> None:
        screen.blit(self.model, self.rect)
        power_text = village_stat.render(f"{self.power}", True, ("#ff0000"))
        screen.blit(power_text, (self.position_x + 25, self.position_y - 25))
        screen.blit(power_img, (self.position_x, self.position_y - 25))

        text_prisoners = village_stat.render(f"{self.prisoners}", True, "Orange")
        screen.blit(text_prisoners, (self.position_x + 25, self.position_y - 45))
        screen.blit(prisoner_img, (self.position_x, self.position_y - 45))

    def move(self, target: Tuple[int]):
        pass
