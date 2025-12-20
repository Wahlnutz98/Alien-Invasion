# Space invaders game guided by the book "Python Crash Course".

import sys
import pygame
from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien




class AlienInvasion:
    """ Class to manage game behavior and assets"""

    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion!")
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()


        self._create_fleet()

    def _create_fleet(self):
        """Creates a fleet of aliens"""

        # Make an alien
        alien = Alien(self)
        self.aliens.add(alien)



    def run_game(self):
        """Star the main loop for the game!"""
        while True:
            self._check_events()
            self.ship.update()
            self.bullets.update()
            self._update_screen()
            self._update_bullets()

            # Fills the screen with the selected RBG colors in the self.bg_color in the INIT method
            self.screen.fill(self.settings.bg_color)
            self.ship.blitme()

            # Makes the most recently drawn screen visible.
            pygame.display.flip()
            self.clock.tick(5_000)

    def _check_events(self):
        # Watches for keyboard and mouse inputs
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_key_down_events(event)
            elif event.type == pygame.KEYUP:
                 self._check_key_up_events(event)

    def _create_fleet(self):
        """Create the fleet of aliens"""
        alien = Alien(self)
        alien_width = alien.rect.width

        current_x = alien_width
        while current_x < (self.settings.screen_width - 2 * alien_width):
            new_alien = Alien(self)
            new_alien.x = current_x
            new_alien.rect.x = current_x
            self.aliens.add(new_alien)
            current_x += 2 * alien_width


    def _check_key_down_events(self, event):
        """respond to key press down"""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE: # To improve later allow space bar to be held and shoot.
            self._fire_bullet()

    def _fire_bullet(self):
        """Creates a new bullet and adds it to the bullet group"""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)


    def _check_key_up_events(self, event):
        """Respond to key press up"""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _update_bullets(self):
        """Updates bullets and gets rid of old off-screen ones"""
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

    def _update_screen(self):
        """Updates images on the screen and flip to new screen"""
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()

        self.ship.blitme()
        self.aliens.draw(self.screen)

        pygame.display.flip()


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()