# ex.13_1 and 13.2
import sys
import pygame
from pygame.sprite import Sprite
from random import randint

class Star(Sprite):
    """Класс звезды (одна звезда)"""
     
    def __init__(self, sf_self):
        super().__init__()
        self.screen = sf_self.screen

        # загрузка изображения и получение квадрата
        self.image = pygame.image.load('onestar1.png')
        self.rect = self.image.get_rect()

        # координаты появления звезды
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Сохранение точной горизонтальной позиции звезды
        self.x = float(self.rect.x)

class Star_Field:
    """Просто выводит звездное поле"""
    
    def __init__(self):
        """Инициализация всего нужного"""
        self.clock = pygame.time.Clock()
        self.backg_color = 0, 0, 139
        self.screen_width = 1000
        self.screen_height = 700
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height))
        pygame.display.set_caption('Star Field')
        self.stars_group = pygame.sprite.Group()
        self._create_field()

    def run_game(self):
        """Запускает основной цикл"""
        while True:
            self._check_event()
            self._update_screen()
            self.clock.tick(60)

    def _check_event(self):
        """ Отслеживает срабатывание мыши """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
    
    def _create_field(self):
        """Создание поля звезд"""
        star = Star(self)
        star_width, star_height = star.rect.size
        current_x, current_y = star_width, star_height
        while current_y < (self.screen_height - 3 * star_height):
            while current_x < (self.screen_width - 2 * star_width):
                self._create_star(current_x, current_y)
                current_x += star_width + 15
            current_x = star_width
            current_y += star_height + 15
    
    def _create_star(self, x_pos, y_pos):
        """Создание звезды"""
        new_star = Star(self)
        r_x = randint(-10, 10)
        r_y = randint(-10, 10)
        x_pos = x_pos + r_x
        y_pos = y_pos + r_y
        new_star.x = x_pos 
        new_star.rect.x = x_pos
        new_star.rect.y = y_pos
        self.stars_group.add(new_star)

    def _update_screen(self):
        """Обновляет экран"""
        # При каждом проходе цикла перерисовается экран
        self.screen.fill(self.backg_color)
        self.stars_group.draw(self.screen)
        pygame.display.flip()

if __name__ == '__main__':
    s_field = Star_Field()
    s_field.run_game()
