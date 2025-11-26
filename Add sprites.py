import pygame

pygame.init()
W, H = 800, 600
screen = pygame.display.set_mode((W, H))

BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
PLAYER_SIZE = 50
PLAYER_SPEED = 5

player_rect = pygame.Rect(50, H // 2 - PLAYER_SIZE // 2, PLAYER_SIZE, PLAYER_SIZE)
obstacle_rect = pygame.Rect(W - 150, H // 2 - 50, 100, 100)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: player_rect.x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT]: player_rect.x += PLAYER_SPEED
    if keys[pygame.K_UP]: player_rect.y -= PLAYER_SPEED
    if keys[pygame.K_DOWN]: player_rect.y += PLAYER_SPEED

    screen.fill(BLACK) 
    pygame.draw.rect(screen, BLUE, player_rect)
    pygame.draw.rect(screen, RED, obstacle_rect)
    pygame.display.flip()

pygame.quit()