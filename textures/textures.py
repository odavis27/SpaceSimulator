import pygame

eve_image = pygame.image.load(".\\textures\\distantIcons\\Eve.png")
eve_image = pygame.transform.scale(eve_image, (16,16))
eve_image_rect=eve_image.get_rect()