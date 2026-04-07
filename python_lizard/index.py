import pygame
import math

# Start pygame
pygame.init()

# Screen size
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Lizard Follow Mouse")

clock = pygame.time.Clock()

# Lizard starting position
lizard_x = WIDTH // 2
lizard_y = HEIGHT // 2

speed = 4

running = True

while running:
    screen.fill((255, 255, 255))  # white background

    # Close window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Get mouse position
    mouse_x, mouse_y = pygame.mouse.get_pos()

    # Calculate direction
    dx = mouse_x - lizard_x
    dy = mouse_y - lizard_y

    distance = math.sqrt(dx**2 + dy**2)

    # Move lizard smoothly
    if distance > 1:
        lizard_x += dx / distance * speed
        lizard_y += dy / distance * speed

    # Draw lizard body
    pygame.draw.circle(screen, (0, 200, 0), (int(lizard_x), int(lizard_y)), 25)

    # Draw eyes
    pygame.draw.circle(screen, (0, 0, 0), (int(
        lizard_x - 8), int(lizard_y - 5)), 4)
    pygame.draw.circle(screen, (0, 0, 0), (int(
        lizard_x + 8), int(lizard_y - 5)), 4)

    # Draw tail
    pygame.draw.line(
        screen,
        (0, 150, 0),
        (int(lizard_x), int(lizard_y)),
        (int(lizard_x - dx * 0.2), int(lizard_y - dy * 0.2)),
        8
    )

    pygame.display.update()
    clock.tick(60)

pygame.quit()
