import pygame

class Ship():
    
    def __init__(self, screen):
        """Initialize the ship and set its starting position."""
        self.screen = screen
        
        # Load the ship image and get its rect.
        self.image = pygame.image.load('images/ship.bmp') # Stores the ship image to a variable
        self.rect = self.image.get_rect() # Accesses the surface's rect attribute (rectangles)
        self.screen_rect = screen.get_rect() # Stores the screen's rect in a variable
        
        # Start each new ship at the bottom center of the screen
        self.rect.centerx = self.screen_rect.centerx # Matches the ship's rect and the screen rect
        self.rect.bottom = self.screen_rect.bottom # The same as the above but on the y-axis
    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect) # blit() method draws the specified image to the screen at the specified position
