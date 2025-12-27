import pygame
import random

pygame.init()

HEIGHT, WIDTH = 500, 800
Pspeed = 5
MOVEMENT_SPEED = Pspeed
Font_Size = 72

screen = pygame.display.set_mode((WIDTH, HEIGHT))
background_image = pygame.transform.scale(
    pygame.image.load("bg.jpg"), (WIDTH, HEIGHT)
)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(pygame.Color('dodgerblue'))
        pygame.draw.rect(self.image, color, pygame.Rect(0, 0, width, height))
        self.rect = self.image.get_rect()

    def move(self, x_change, y_change):
        self.rect.x = max(min(self.rect.x + x_change, WIDTH - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + y_change, HEIGHT - self.rect.height), 0)

# Setup
pygame.display.set_caption("Sprite Collision")
all_sprites = pygame.sprite.Group()

sprite1 = Sprite(pygame.Color('black'), 20, 30)
sprite1.rect.x = random.randint(0, WIDTH - sprite1.rect.width)
sprite1.rect.y = random.randint(0, HEIGHT - sprite1.rect.height)
all_sprites.add(sprite1)

sprite2 = Sprite(pygame.Color('red'), 20, 30)
sprite2.rect.x = random.randint(0, WIDTH - sprite2.rect.width)
sprite2.rect.y = random.randint(0, HEIGHT - sprite2.rect.height)
all_sprites.add(sprite2)

# Win text
font = pygame.font.Font(None, Font_Size+30)
win_text = font.render("YOU WIN", True, 'black')
win_rect = win_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))

running, won = True, False
clock = pygame.time.Clock()

# Main game loop
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT or (
            event.type == pygame.KEYDOWN and event.key == pygame.K_x
        ):
            running = False

    if not won:
        keys = pygame.key.get_pressed()
        x_change = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * MOVEMENT_SPEED
        y_change = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * MOVEMENT_SPEED

        sprite1.move(x_change, y_change)

        if sprite1.rect.colliderect(sprite2.rect):
            all_sprites.remove(sprite2)
            won = True

    screen.blit(background_image, (0, 0))
    all_sprites.draw(screen)

    if won:
        screen.blit(win_text, win_rect)

    pygame.display.update()

pygame.quit()
