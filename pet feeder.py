
import pygame
import random

pygame.init()

# Screen
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pet Food Collector")

clock = pygame.time.Clock()

# Font
font = pygame.font.SysFont("Arial", 35)

# Background
background = pygame.Surface((800, 600))
background.fill((180, 220, 255))

# Pet
pet = pygame.Rect(350, 450, 50, 50)

# Food class
class Food(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((30, 30))
        self.image.fill((150, 80, 30))

        self.rect = self.image.get_rect()

        self.rect.x = random.randint(0, 770)
        self.rect.y = random.randint(50, 550)

# Food group
food_group = pygame.sprite.Group()

# Create 10 food items
for i in range(10):
    food = Food()
    food_group.add(food)

# Score
score = 0
running = True

# Main game loop
while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    # Move pet
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        pet.x -= 5

    if keys[pygame.K_RIGHT]:
        pet.x += 5

    if keys[pygame.K_UP]:
        pet.y -= 5

    if keys[pygame.K_DOWN]:
        pet.y += 5

    # Keep pet inside screen
    pet.clamp_ip(screen.get_rect())

    # Check food collection
    for food in food_group.copy():

        if pet.colliderect(food.rect):
            food.kill()
            score += 1

    # Draw background
    screen.blit(background, (0, 0))

    # Draw pet
    pygame.draw.ellipse(
        screen, (150, 80, 200), pet
    )

    # Draw food
    food_group.draw(screen)

    # Show score
    text = font.render(
        "Food: " + str(score), True, (0, 0, 0)
    )

    screen.blit(text, (20, 20))

    # Completion message
    if len(food_group) == 0:

        message = font.render(
            "YOU COLLECTED ALL FOOD!",
            True, (0, 150, 0)
        )

        screen.blit(
            message,
            message.get_rect(center=(400, 300))
        )

    pygame.display.update()

    clock.tick(60)

pygame.quit()
