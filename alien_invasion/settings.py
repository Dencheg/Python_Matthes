class Settings:
    """Класс для хранение настроек игры 'Инопланетное вторжение'"""
    
    def __init__(self):
        """Инициализирует настройки игры"""
        # Параметры экрана
        self.screen_height = 800
        self.screen_width = 1200
        self.bg_color = (230, 230, 230) 
        self.ship_speed = 1.5
        # bullet
        self.bullet_speed = 2.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3
        # Настройки пришельцев
        self.alien_speed = 1.0
        self.drop_speed = 10
        # fleet_direction = 1 обозначает движение вправо; а -1 - влево.
        self.fleet_direction = 1
        

        