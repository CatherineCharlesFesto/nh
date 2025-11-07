import pygame

pygame.init()

# Create the display surface object of specific dimension.

window = pygame.display.set_mode((400, 400))

# Fill the screen with white color

window.fill((255, 255, 255))
done=False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done=True
    pygame.draw.rect(window, (0, 125, 255), pygame.Rect(30, 30, 60, 60))
    pygame.display.flip()