# ex.12.2
import pygame
import sys
from pygame.sprite import Sprite

class Airship:
    """Описание и управление самолетом"""

    def __init__(self, sky):
        """Инициализация атрибутов самолета"""
        self.screen = sky.screen
        self.screen_rect = sky.screen.get_rect()
        self.origin_image = pygame.image.load('Tu2.png')
        self.image = pygame.transform.rotate(self.origin_image, -90)
        self.rect = self.image.get_rect()


        self.rect.midleft = self.screen_rect.midleft
        # self.flag_right = False
        # self.flag_left = False
        self.flag_up = False
        self.flag_down = False  

    def blit_ship(self):
        self.screen.blit(self.image, self.rect)

    def moved(self):
        # ex.12.4
        # if self.flag_right == True:
        #     self.rect.x += 1
        # if self.flag_left == True:
        #     self.rect.x -= 1
        if self.flag_up == True and self.rect.top > 0:
            self.rect.y -= 1
        if self.flag_down == True and self.rect.bottom < self.screen_rect.bottom:
            self.rect.y += 1

class Bullet(Sprite):
    """Управляет пулями самолета"""
    
    def __init__(self, sky):
        """Инициализация атрибутов пули (в текущей позиции корабля)"""
        super().__init__()
        self.screen = sky.screen
        self.color = 35, 35, 35
        self.rect = pygame.Rect(0, 0, 15, 3)
        self.rect.midright = sky.airship.rect.midright
        self.x = float(self.rect.x)

    def update(self):
        """Перемещает снаряд по горизонтали"""
        self.x += 2.0
        self.rect.x = self.x

    def draw_bullet(self):
        """Выводит снаряд на экран"""
        pygame.draw.rect(self.screen, self.color, self.rect) 



class Sky:
    """Выводит лазурное небо"""

    def __init__(self):
        """Инициализирует атрибуты"""
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        self.bg_color = 0, 127, 255
        pygame.display.set_caption('Sky')
        self.clock = pygame.time.Clock()
        self.airship = Airship(self)
        self.bullets = pygame.sprite.Group()


    def run_game(self):
        """Запускает основной цикл игры"""
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.airship.flag_up = True
                    if event.key == pygame.K_DOWN:
                        self.airship.flag_down = True
                    # if event.key == pygame.K_LEFT:
                    #     self.airship.flag_left = True
                    # if event.key == pygame.K_RIGHT:
                    #     self.airship.flag_right = True
                    print(pygame.key.name(event.key)) # ex.12.5 с доработкой
                    if event.key == pygame.K_SPACE:
                        self._fire_bullet()
                elif event.type == pygame.KEYUP:
                    if event.key == pygame.K_UP:
                        self.airship.flag_up = False
                    if event.key == pygame.K_DOWN:
                        self.airship.flag_down = False
                    # if event.key == pygame.K_LEFT:
                    #     self.airship.flag_left = False
                    # if event.key == pygame.K_RIGHT:
                    #     self.airship.flag_right = False
                    # # print(event.key) # ex.12.5
        
                

            self.airship.moved()
            self.bullets.update()
            pygame.display.flip()
            self.screen.fill(self.bg_color)
            for bullet in self.bullets.sprites():
                bullet.draw_bullet()
            for bullet in self.bullets.copy():
                if bullet.rect.left >= 800:
                    self.bullets.remove(bullet)            
            self.airship.blit_ship()
            self.clock.tick(60)
            print(len(self.bullets))


    def _fire_bullet(self):
        """Создает новый снаряд и добавляет его в группу bullets."""
        new_bullet = Bullet(self)
        self.bullets.add(new_bullet)
        

if __name__ == '__main__':
    sk = Sky()
    sk.run_game()
