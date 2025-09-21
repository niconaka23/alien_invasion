import pygame # Contains the functionality to make a game
from settings import Settings # Imports the Settings class from the 'settings.py' file'
from ship import Ship # Imports the Ship class from the 'ship.py' file
import game_functions as gf

def run_game():
    pygame.init() # Initializes background settings for pygame
    ai_settings = Settings() # Creates an instance of Settings and calls it 'ai_settings'
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height))
    pygame.display.set_caption("Alien Invasion") # Sets the name of the pygame window
    
    # Make a ship
    ship = Ship(screen)
    
    # Start the main animation loop of the game
    while True:
        
        gf.check_events()
        
        screen.fill(ai_settings.bg_color) # Sets the pygame window background color to the 'bg_color' variable (white in this case) from RGB code.
        ship.blitme()
                
        # Make the most recently drawn screen visible
        pygame.display.flip() # It draws an empty screen each time it goes through the loop, updating the display.
        
run_game() # Initializes the game
                
        
    
