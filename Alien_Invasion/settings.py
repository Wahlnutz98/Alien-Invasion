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
        self.ship_speed = 2
        self.ship_limit = 3

        # Bullet settings
        self.bullet_speed = 3
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60,60)
        self.bullets_allowed = 50

        # Alien Settings
        self.alien_speed = .25
        self.fleet_drop_speed = 25
        # Fleet direction of represents 1. -1 = left
        self.fleet_direction = 1

