# import os
import random
import pygame
from .persons import Archers, Cavalery, Infantry, Player
from ..variables import (
    village_img,
    village_name,
    village_stat,
    power_img,
    people_img,
    camp_img,
    prisoner_img,
    flame_img,
)


class Village:
    _model = village_img

    def __init__(
        self,
        x: float,
        y: float,
        name: str,
        power=None,
        people=None,
    ) -> None:
        self.position_x = x
        self.position_y = y
        self.name = name
        self.power = power if power is not None else random.randint(0, 10)
        self.people = people if people is not None else random.randint(5, 30)

        self.in_flame = False
        self.flame_start_time = 0
        self.flame_duration = 25000

        self.is_can_spawn = True
        self.spawn_start_time = 0
        self.spawn_duration = 20000

    @property
    def rect(self):
        return self._model.get_rect(topleft=(self.position_x, self.position_y))

    def draw(self, screen: pygame.Surface, player: Player) -> None:
        screen.blit(self._model, self.rect)
        if self.in_flame:
            flame_pos = (
                self.rect.centerx - flame_img.get_width() // 2,
                self.rect.centery - flame_img.get_height() // 2,
            )
            screen.blit(flame_img, flame_pos)

        name_text = village_name.render(self.name, True, ("#ffbf00"))
        power_text = village_stat.render(f"{self.power}", True, ("Blue"))
        people_text = village_stat.render(f"{self.people}", True, ("#ffbf00"))

        screen.blit(name_text, (self.position_x, self.position_y - 40))

        screen.blit(power_text, (self.position_x + 25, self.position_y - 60))
        screen.blit(power_img, (self.position_x, self.position_y - 60))

        screen.blit(people_text, (self.position_x + 25, self.position_y - 80))
        screen.blit(people_img, (self.position_x, self.position_y - 80))

        self._touch(player)

    def _touch(self, player: Player):
        if player.rect.colliderect(self.rect) and not self.in_flame:
            player.power -= self.power
            self.power = 0

            if player.power <= 0:
                return

            player.prisoners += self.people
            self.people = 0
            self.in_flame = True
            self.flame_start_time = pygame.time.get_ticks()

        if self.in_flame:
            now = pygame.time.get_ticks()
            if now - self.flame_start_time >= self.flame_duration:
                self.in_flame = False

    def recruitment(self):
        is_recruitment = random.randint(0, 2)
        is_can_recruit = self.power * 3 <= self.people

        if (
            is_recruitment == 1
            and is_can_recruit
            and self.people > 6
            and not self.in_flame
        ):
            self.power += 1
        elif is_recruitment == 2:
            self.people += 1

    def spawnPerson(self):
        type_of_person = random.randint(0, 200)
        person = None

        if not self.is_can_spawn:
            now = pygame.time.get_ticks()
            if now - self.spawn_start_time >= self.spawn_duration:
                self.is_can_spawn = True

        if self.power == 0 or self.in_flame or not self.is_can_spawn:
            return None

        if type_of_person < 2:
            person = Infantry(x=self.position_x, y=self.position_y, power=self.power)
            self.power = 0
        elif type_of_person < 3:
            max_cavalery = 10

            if self.power <= max_cavalery:
                person = Cavalery(
                    x=self.position_x, y=self.position_y, power=self.power
                )
                self.power = 0
            else:
                person = Cavalery(
                    x=self.position_x, y=self.position_y, power=max_cavalery
                )
                self.power -= max_cavalery
        elif type_of_person < 5:  # Вернуть на < 5
            max_archers = 8

            if self.power <= max_archers:
                person = Archers(x=self.position_x, y=self.position_y, power=self.power)
                self.power = 0
            else:
                person = Archers(
                    x=self.position_x, y=self.position_y, power=max_archers
                )
                self.power -= max_archers
        else:
            pass

        if person:
            self.is_can_spawn = False
            self.spawn_start_time = pygame.time.get_ticks()
            return person


class RaidersCamp:
    _model = camp_img

    def __init__(self, x: float, y: float, power=0, prisoners=0) -> None:
        self.position_x = x
        self.position_y = y
        self.power = power
        self.prisoners = prisoners

    @property
    def rect(self):
        return self._model.get_rect(topleft=(self.position_x, self.position_y))

    def draw(self, screen: pygame.Surface, player: Player):
        screen.blit(self._model, self.rect)

        text_prisoners = village_stat.render(f"{self.prisoners}", True, "Orange")
        text_power = village_stat.render(f"{self.power}", True, "#ff0000")

        screen.blit(text_power, (self.position_x + 25, self.position_y - 30))
        screen.blit(power_img, (self.position_x, self.position_y - 30))

        screen.blit(text_prisoners, (self.position_x + 25, self.position_y - 50))
        screen.blit(prisoner_img, (self.position_x, self.position_y - 50))

        if player.rect.colliderect(self.rect):
            self._givePower(player)
            self._getPrisoners(player)

    def recruitment(self):
        is_recruitment = random.randint(0, 1)

        if self.prisoners > 0:
            self.prisoners -= 1

            if is_recruitment:
                self.power += 1

    def _givePower(self, Raider: Player) -> None:
        if self.power != 0:
            Raider.power += self.power
            self.power = 0

    def _getPrisoners(self, Raider: Player) -> None:
        if Raider.prisoners != 0:
            self.prisoners = Raider.prisoners
            Raider.prisoners = 0
