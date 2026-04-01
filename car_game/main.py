import pygame
import random

pygame.init()

# экран
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

# машина игрока
car_w, car_h = 50, 100
car_x = WIDTH // 2 - car_w // 2
car_y = HEIGHT - 120
car_speed = 6

# враг
enemy_w, enemy_h = 50, 100
enemy_x = random.randint(0, WIDTH - enemy_w)
enemy_y = -100
enemy_speed = 6

# дорога (движение)
road_y1 = 0
road_y2 = -HEIGHT
road_speed = 5

score = 0
running = True

while running:
    clock.tick(60)

    # выход
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # управление
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and car_x > 0:
        car_x -= car_speed
    if keys[pygame.K_RIGHT] and car_x < WIDTH - car_w:
        car_x += car_speed

    # движение дороги
    road_y1 += road_speed
    road_y2 += road_speed
    if road_y1 >= HEIGHT:
        road_y1 = -HEIGHT
    if road_y2 >= HEIGHT:
        road_y2 = -HEIGHT

    # движение врага
    enemy_y += enemy_speed
    if enemy_y > HEIGHT:
        enemy_y = -100
        enemy_x = random.randint(0, WIDTH - enemy_w)
        score += 1

    # столкновение
    if (car_x < enemy_x + enemy_w and
        car_x + car_w > enemy_x and
        car_y < enemy_y + enemy_h and
        car_y + car_h > enemy_y):
        print("GAME OVER")
        pygame.time.delay(1000)
        running = False

    # фон (дорога)
    screen.fill((40, 40, 40))

    pygame.draw.rect(screen, (255, 255, 255), (WIDTH//2 - 5, road_y1, 10, 100))
    pygame.draw.rect(screen, (255, 255, 255), (WIDTH//2 - 5, road_y2, 10, 100))

    # машина
    pygame.draw.rect(screen, (0, 0, 255), (car_x, car_y, car_w, car_h))

    # враг
    pygame.draw.rect(screen, (255, 0, 0), (enemy_x, enemy_y, enemy_w, enemy_h))

    # счёт
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.update()
