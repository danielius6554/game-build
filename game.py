import pygame, random, sys

pygame.init()
w, h = 600, 400
screen = pygame.display.set_mode((w, h))
clock = pygame.time.Clock()

# Colors
BLUE = (0, 100, 255)
RED = (255, 50, 50)
WHITE = (255, 255, 255)

# Player and target
player = pygame.Rect(50, 180, 40, 40)
target = pygame.Rect(random.randint(0, w-40), random.randint(0, h-40), 40, 40)

speed = 5
target_speed = [3, 3]
time_left = 20 * 60  # 20 seconds * 60 fps

font = pygame.font.SysFont(None, 32)
running = True
win = False

while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: player.x -= speed
    if keys[pygame.K_RIGHT]: player.x += speed
    if keys[pygame.K_UP]: player.y -= speed
    if keys[pygame.K_DOWN]: player.y += speed

    # Move target
    target.x += target_speed[0]
    target.y += target_speed[1]
    if target.left < 0 or target.right > w: target_speed[0] *= -1
    if target.top < 0 or target.bottom > h: target_speed[1] *= -1

    # Check collision
    if player.colliderect(target):
        win = True
        running = False

    # Timer
    time_left -= 1
    if time_left <= 0:
        win = False
        running = False

    # Draw
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, RED, target)
    msg = font.render("Use arrows to catch red square!", True, (0,0,0))
    timer = font.render(f"Time: {time_left//60}", True, (0,0,0))
    screen.blit(msg, (10, 10))
    screen.blit(timer, (500, 10))
    pygame.display.flip()
    clock.tick(60)

# End screen
screen.fill(WHITE)
end_text = font.render("You WIN!" if win else "You LOSE!", True, (0,0,0))
screen.blit(end_text, (250, 180))
pygame.display.flip()
pygame.time.wait(3000)
pygame.quit()