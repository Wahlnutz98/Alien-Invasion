# Alien specs

import pygame
from pygame.sprite import Sprite

class Alien(Sprite):

    def __init__(self, ai_game):
        """Initialize alien and its starting position"""

        super().__init__()
        self.screen = ai_game.screen


        # Load the alien and sets its rect attribute
        self.image = pygame.image.load('images/alien.bmp')
        self.rect = self.image.get_rect()

        # Start each alien at the top near the left of the screen
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store the aliens horizontal position
        self.x = float(self.rect.x)

