import pygame
import random

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Player vs. Enemies")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

PLAYER_SIZE = 50
player_x = SCREEN_WIDTH // 2 - PLAYER_SIZE // 2
player_y = SCREEN_HEIGHT - PLAYER_SIZE - 10
player_speed = 5

ENEMY_SIZE = 30
NUM_ENEMIES = 7
enemies = []

score = 0
font = pygame.font.Font(None, 36)

for _ in range(NUM_ENEMIES):
    enemy_x = random.randint(0, SCREEN_WIDTH - ENEMY_SIZE)
    enemy_y = random.randint(50, SCREEN_HEIGHT // 2)
    enemies.append(pygame.Rect(enemy_x, enemy_y, ENEMY_SIZE, ENEMY_SIZE))

running = True
clock=pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < SCREEN_WIDTH - PLAYER_SIZE:
        player_x += player_speed
    if keys[pygame.K_UP] and player_y > 0:
        player_y -= player_speed
    if keys[pygame.K_DOWN] and player_y < SCREEN_HEIGHT - PLAYER_SIZE:
        player_y += player_speed

    player_rect = pygame.Rect(player_x, player_y, PLAYER_SIZE, PLAYER_SIZE)

    for enemy in enemies[:]:
        if player_rect.colliderect(enemy):
            score += 1
            enemies.remove(enemy)
            new_enemy_x = random.randint(0, SCREEN_WIDTH - ENEMY_SIZE)
            new_enemy_y = random.randint(50, SCREEN_HEIGHT // 2)
            enemies.append(pygame.Rect(new_enemy_x, new_enemy_y, ENEMY_SIZE, ENEMY_SIZE))

    screen.fill(WHITE)

    pygame.draw.rect(screen, BLUE, player_rect)

    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(90)

pygame.quit()