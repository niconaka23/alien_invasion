import sys # Used to exit the game when the player quits
import pygame # Contains the functionality to make a game

def check_events():
    """Respond to key presses and mouse events."""
    # Watch for keyboard and mouse events.
    for event in pygame.event.get(): # pygame.event.get() is a method that accesses the events detected by pygame
        if event.type == pygame.QUIT: # When the player clicks the game window's close button, it exits the game.
                sys.exit()
