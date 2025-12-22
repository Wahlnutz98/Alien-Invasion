#Settings for alien_game

class Settings:
    """Class to manage settings in alien_game.py"""

    def __init__(self):
        """Initialize game settings"""

        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        # Ship Settings
        self.ship_speed = 5.5
        self.ship_limit = 2

        # Bullet settings
        self.bullet_speed = 1.5
        self.bullet_width = 3.5
        self.bullet_height = 15
        self.bullet_color = (60, 60,60)
        self.bullets_allowed = 5

        # Alien Settings
        self.alien_speed = .5
        self.fleet_drop_speed = 5

        # Fleet direction of represents 1. -1 = left
        self.fleet_direction = 1

        # Game speed
        self.speedup_scale = 1.3
        self.score_scale = 1.5
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
         self.ship_speed = 1.5
         self.bullet_speed = 2.5
         self.alien_speed = 1.0
         self.fleet_direction = 1

        # Score settings
         self.alien_points = 50

    def increase_speed(self):
        """Increases speed settings"""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed += self.speedup_scale
        self.alien_speed *= self.speedup_scale

        self.alien_points = int(self.alien_points * self.score_scale)
