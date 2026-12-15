import sys
import pygame
from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien

class AlienInvasion:
    """Класс для управления ресурсом и поведением игры"""

    def __init__(self):
        """Инициализирует игру и создает игровые ресурсы"""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        # windowed ###########
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        ######################
        # fullscreen ##########
        # self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        # self.settings.screen_width = self.screen.get_rect().width
        # self.settings.screen_height = self.screen.get_rect().height
        ######################
        pygame.display.set_caption('Alien Invasion')
        self.bg_color = (self.settings.bg_color)
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()

    def run_game(self):
        """Запускает основной цикл игры"""
        while True:
            self._check_event()
            self.ship.update()
            self._update_bullets()
            self._update_aliens()
            self._update_screen()
            self.clock.tick(60)

    def _update_screen(self):
        """Обновление экрана """
        # При каждом проходе цикла перерисовается экран
        self.screen.fill(self.bg_color)
        # Отрисовывает пулю
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        # Отоброжение последнего прорисованного экрана
        pygame.display.flip()

    def _check_event(self):
        """ Отслеживает срабатывание клавиатуры и мыши """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._key_down_event(event)      
            elif event.type == pygame.KEYUP:
                self._key_up_event(event)

    def _create_fleet(self):
        """Создает флот пришельцев"""
        # Создание пришельца
        # Создание пришельца и вычисление количества пришельцев в ряду
        # Интервал между соседними пришельцами равен ширине пришельца
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size # widht поменял на size
        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 3 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width
            # Конец ряда: сбрасываем значение х и инкрементируем значение у.
            current_x = alien_width
            current_y += 2 * alien_height

    def _create_alien(self, x_position, y_position):
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _check_fleet_edges(self):
        """Реагирует на достижение пришельцем края экрана."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                print(alien.check_edges())
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Опускает весь флот и меняет его направление"""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.drop_speed
        self.settings.fleet_direction *= -1

    def _update_aliens(self):
        """Обновляет позиции всех пришелцов во флоте"""
        self._check_fleet_edges()
        self.aliens.update()

    def _fire_bullet(self):
        """Создает новый снаряд и включает его в группу"""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):
        """Обновляет позиции снарядов и удаляет старые снаряды"""
        self.bullets.update()
        # Удаление снарядов вышедших за экран
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
            # print(len(self.bullets))
        self._chek_bullet_alian_collision()

    def _chek_bullet_alian_collision(self):
        """Обрабатывает коллиззии снарядов с пришельцами"""
        # Проверка попадания в пришельца
        # При обнаружении попдания удалить снаряд и пришельца
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, 
                                               True, True)
        if not self.aliens:
            # Уничтожение существующих снарядов и создание нового флота.
            self.bullets.empty()
            self._create_fleet()
        
    def _key_down_event(self, event):
        """События нажатие клавиши"""
        if event.key == pygame.K_RIGHT:
            self.ship.move_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.move_left = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
            
    def _key_up_event(self, event):
        """События отпускания клавиши"""
        if event.key == pygame.K_RIGHT:
            self.ship.move_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.move_left = False


if __name__ == '__main__':
    # Создание экземпляра класса игры и запуск
    ai = AlienInvasion()
    ai.run_game()