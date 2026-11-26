import random
import pygame
print(pygame.version.ver)

pygame.init()
screen = pygame.display.set_mode((600, 500))
pygame.display.set_caption("Танки 2Д")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 26)
player = pygame.Rect(275, 420, 50, 50)
enemy = pygame.Rect(random.randint(0, 550), 0, 50, 50)
bullets = []
score = 0
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bullets.append(pygame.Rect(player.centerx - 3, player.top, 6, 14))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5
    player.clamp_ip(screen.get_rect())
    enemy.y += 2
    
    for bullet in bullets[:]:
        bullet.y -= 8
        if bullet.colliderect(enemy):
            bullets.remove(bullet)
            score += 1
            enemy.topleft = (random.randint(0, 550), -50)
        elif bullet.bottom < 0:
            bullets.remove(bullet)

    if enemy.top > 500 or enemy.colliderect(player):
        score = 0
        enemy.topleft = (random.randint(0, 550), -50)
    
    screen.fill((30, 40, 35))    
    for tank, color in [(player, (60, 200, 90)), (enemy, (220, 70, 60))]:
        pygame.draw.rect(screen, (80, 80, 80), tank)
        pygame.draw.rect(screen, color, tank.inflate(-12, -4))
        pygame.draw.circle(screen, color, tank.center, 12)
        if tank == player:
            direction = -1
        else:
            direction = 1
        pygame.draw.line(screen, color, tank.center,
                         (tank.centerx, tank.centery + direction * 35), 6)

    for bullet in bullets:
        pygame.draw.rect(screen, (255, 220, 70), bullet)
    screen.blit(font.render("Счёт: " + str(score), True, "white"), (10, 10))
    screen.blit(font.render("← → — движение, пробел — выстрел", True, "white"), (10, 465))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

