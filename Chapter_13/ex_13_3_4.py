import sys
import pygame
from pygame.sprite import Sprite
from random import randint

class Rain(Sprite):
    """Дождь"""

    def __init__(self, rsky):
        super().__init__()
        """Вводим все необходимое"""
        self.screen = rsky.main_screen
        # загрузка изображения и получение квадрата
        self.image = pygame.image.load('water.png')
        self.rect = self.image.get_rect()

        # координаты появления дождинки
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        
        # Сохранение точной горизонтальной позиции звезды
        self.rect.x = float(self.rect.x)
    
class Rain_Sky:
    """Небо с дождем"""

    def __init__(self):
        """Инициализируем все необходимое"""
        self.clock = pygame.time.Clock()
        self.screen_width = 1000
        self.screen_height = 700
        self.screen_color = 0, 127, 255
        self.main_screen = pygame.display.set_mode((self.screen_width,
                                                    self.screen_height))
        pygame.display.set_caption('Rain')
        self.rain_group = pygame.sprite.Group()
        self.drop_speed = 2
        self.timer = 0

    def run_game(self):
        """Главный цикл игры"""
        while True:
            self._check_event()
            if len(self.rain_group) < 5000:
                self._create_rain()
            self._del_one_rain()
            self._drop_rain()
            self.stimer()
            self._update_screen()
            self.clock.tick(60)

    def stimer(self):
        t = self.clock.tick(60)
        self.timer = self.timer + t
        if self.timer > 50:
            self.timer = 0
        print(self.timer)


    def _create_rain(self):
        """Создаем дождь"""
        rain = Rain(self)
        rain_width, rain_height = rain.rect.size
        current_x, current_y = rain_width, 0
        # while current_y < (self.screen_height):
        while current_x < (self.screen_width) and self.timer == 50:
            self._create_one_rain(current_x, current_y)
            current_x += rain_width
            # current_x = rain_width
            # current_y += rain_height

    def _create_one_rain(self, x_pos, y_pos):
        """Cоздание дождинки"""
        new_rain = Rain(self)
        ran_x = randint(-1000, 1000)
        ran_y = randint(-10, 10)
        x_pos = x_pos + ran_x
        y_pos = y_pos + ran_y
        new_rain.x = x_pos
        new_rain.rect.x = x_pos
        new_rain.rect.y = y_pos
        self.rain_group.add(new_rain)

    def _del_one_rain(self):
        for rains in self.rain_group.copy():
            if rains.rect.top > self.screen_height:
                self.rain_group.remove(rains)
        print(len(self.rain_group))
        
    def _update_screen(self):
        """Обновляет экран"""
        # При каждом проходе цикла перерисовается экран
        self.main_screen.fill(self.screen_color)
        self.rain_group.draw(self.main_screen)
        pygame.display.flip()

    def _check_event(self):
        """ Отслеживает срабатывание мыши """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

    def _drop_rain(self):
        for one_rain in self.rain_group:
            one_rain.rect.y += self.drop_speed

if __name__ == '__main__':
    RaSk = Rain_Sky()
    RaSk.run_game()


