import pygame
import random

pygame.init()

WIDTH = 500
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Star eating game")

clock = pygame.time.Clock()
FPS = 60

BG_COLOR = (30, 30, 30)
PLAYER_COLOR = (30, 144, 255)
STAR_COLOR = (255, 255, 0)
OBSTACLE_COLOR = (255, 50, 50)
TEXT_COLOR = (255, 255, 255)

PLAYER_W = 40
PLAYER_H = 40
STAR_R = 12
OBSTACLE_W = 25
OBSTACLE_H = 25

player_x = WIDTH // 2
player_y = HEIGHT - 60
player_speed = 6

star_list = []
obs_list = []
flash_effects = []
score = 0
game_over = False

font = pygame.font.SysFont(None, 36)

def create_star():
    x = random.randint(STAR_R, WIDTH - STAR_R)
    y = -STAR_R
    speed = random.randint(3, 6)
    star_list.append([x, y, speed])

def create_obstacle():
    x = random.randint(OBSTACLE_W//2, WIDTH - OBSTACLE_W//2)
    y = -OBSTACLE_H
    speed = random.randint(4, 11)
    dir_x = random.choice([-2, 2])
    obs_list.append([x, y, speed, dir_x])

def check_collision(x1, y1, w1, h1, x2, y2, w2, h2):
    if (x1 < x2 + w2 and
        x1 + w1 > x2 and
        y1 < y2 + h2 and
        y1 + h1 > y2):
        return True
    return False


frame = 0
running = True
while running:
    clock.tick(FPS)
    frame += 1
    screen.fill(BG_COLOR)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 0:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < WIDTH - PLAYER_W:
            player_x += player_speed

        if frame % 25 == 0:
            create_star()
        if frame % 50 == 0:
            create_obstacle()

        for star in star_list[:]:
            star[1] += star[2]
            if check_collision(player_x, player_y, PLAYER_W, PLAYER_H,
                               star[0]-STAR_R, star[1]-STAR_R, STAR_R*2, STAR_R*2):
                flash_effects.append([star[0], star[1], 5, 255])
                star_list.remove(star)
                score += 10
                continue
            if star[1] > HEIGHT:
                star_list.remove(star)
                continue
            pygame.draw.circle(screen, STAR_COLOR, (star[0], star[1]), STAR_R)

        for obs in obs_list[:]:
            obs[1] += obs[2]
            obs[0] += obs[3]
            if obs[0] <= 0 or obs[0] >= WIDTH - OBSTACLE_W:
                obs[3] *= -1
            if check_collision(player_x, player_y, PLAYER_W, PLAYER_H,
                               obs[0], obs[1], OBSTACLE_W, OBSTACLE_H):
                game_over = True
                continue
            if obs[1] > HEIGHT:
                obs_list.remove(obs)
                continue
            pygame.draw.rect(screen, OBSTACLE_COLOR, (obs[0], obs[1], OBSTACLE_W, OBSTACLE_H))

        for flash in flash_effects[:]:
            x, y, size, alpha = flash
            flash[2] += 2
            flash[3] -= 8

            if flash[3] <= 0:
                flash_effects.remove(flash)
                continue

            flash_surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(flash_surf, (255, 255, 255, alpha), (size, size), size)
            screen.blit(flash_surf, (x - size, y - size))

    pygame.draw.rect(screen, PLAYER_COLOR, (player_x, player_y, PLAYER_W, PLAYER_H))

    score_text = font.render(f"Score: {score}", True, TEXT_COLOR)
    screen.blit(score_text, (10, 10))

    if game_over:
        over_text = font.render("GAME OVER", True, (255, 0, 0))
        screen.blit(over_text, (WIDTH//2 - 80, HEIGHT//2))

    pygame.display.flip()

pygame.quit()




























