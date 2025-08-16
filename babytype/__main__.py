
import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
screen_info = pygame.display.Info()
screen_width, screen_height = screen_info.current_w, screen_info.current_h

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Create the screen
screen = pygame.display.set_mode((screen_width, screen_height), pygame.FULLSCREEN)
pygame.display.set_caption("BabyType")

# List to hold active animations
animations = []

class ShapeAnimation:
    def __init__(self):
        self.x = random.randint(100, screen_width - 100)
        self.y = random.randint(100, screen_height - 100)
        self.size = random.randint(20, 100)
        self.color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        self.lifetime = 60  # Animation lasts for 60 frames
        self.shape_type = random.choice(['rect', 'circle'])

    def update(self):
        self.lifetime -= 1

    def draw(self, surface):
        if self.shape_type == 'rect':
            pygame.draw.rect(surface, self.color, (self.x, self.y, self.size, self.size))
        elif self.shape_type == 'circle':
            pygame.draw.circle(surface, self.color, (self.x, self.y), self.size // 2)

def main():
    running = True
    clock = pygame.time.Clock()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # Ignore the quit event to prevent closing from window manager
                pass
            if event.type == pygame.KEYDOWN:
                # Check for Ctrl+C
                if event.key == pygame.K_c and pygame.key.get_mods() & pygame.KMOD_CTRL:
                    print("Exiting on Ctrl+C")
                    running = False
                else:
                    animations.append(ShapeAnimation())

        # Update and draw animations
        screen.fill(WHITE)
        
        for anim in animations[:]:
            anim.update()
            if anim.lifetime <= 0:
                animations.remove(anim)
            else:
                anim.draw(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
