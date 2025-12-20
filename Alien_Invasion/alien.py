# Alien specs

import pygame
from pygame.sprite import Sprite



class Alien(Sprite):

    def __init__(self, ai_game):
        """Initialize alien and its starting position"""

        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        # Load the alien and sets its rect attribute
        self.image = pygame.image.load('images/alien.bmp')
        self.rect = self.image.get_rect()

        # Start each alien at the top near the left of the screen
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store the aliens horizontal position
        self.x = float(self.rect.x)

    def check_edges(self):
        """Returns True if alien hit the edge of the screen"""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)


    def update(self):
        """Move the alien to the right"""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x


