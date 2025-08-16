
import pygame
import random
import sys
import math

# Initialize Pygame
pygame.init()

# Screen dimensions
screen_info = pygame.display.Info()
screen_width, screen_height = screen_info.current_w, screen_info.current_h

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Bright, friendly colors for the background
colors = [
    (255, 182, 193),  # Light Pink
    (255, 223, 186),  # Light Yellow
    (204, 255, 204),  # Light Green
    (173, 216, 230),  # Light Blue
    (221, 160, 221),  # Plum
]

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
        self.max_lifetime = 120  # Total frames the animation will last
        self.lifetime = self.max_lifetime
        self.shape_type = random.choice(['rect', 'circle'])

    def update(self):
        self.lifetime -= 1

    def draw(self, surface):
        # Calculate alpha based on remaining lifetime
        alpha = int(255 * (self.lifetime / self.max_lifetime))
        
        # Create a temporary surface for the shape
        shape_surf = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        
        if self.shape_type == 'rect':
            pygame.draw.rect(shape_surf, self.color + (alpha,), (0, 0, self.size, self.size))
        elif self.shape_type == 'circle':
            pygame.draw.circle(shape_surf, self.color + (alpha,), (self.size // 2, self.size // 2), self.size // 2)
            
        surface.blit(shape_surf, (self.x, self.y))

def get_background_color(tick):
    # Cycle through colors smoothly using a sine wave
    color_index = (tick // 2000) % len(colors)
    next_color_index = (color_index + 1) % len(colors)
    
    color1 = colors[color_index]
    color2 = colors[next_color_index]
    
    # t is a value from 0 to 1 that represents the transition progress
    t = (tick % 2000) / 2000
    
    # Smooth step interpolation
    t = t * t * (3 - 2 * t)

    # Interpolate between the two colors
    r = int(color1[0] + (color2[0] - color1[0]) * t)
    g = int(color1[1] + (color2[1] - color1[1]) * t)
    b = int(color1[2] + (color2[2] - color1[2]) * t)
    
    return (r, g, b)

def main():
    running = True
    clock = pygame.time.Clock()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pass
            if event.type == pygame.KEYDOWN:
                mods = pygame.key.get_mods()
                # Ignore Caps Lock state for Ctrl+C check
                if event.key == pygame.K_1 and (mods & ~pygame.KMOD_CAPS & pygame.KMOD_CTRL):
                    print("Exiting on Ctrl+1")
                    running = False
                else:
                    animations.append(ShapeAnimation())

        # Update background color
        bg_color = get_background_color(pygame.time.get_ticks())
        screen.fill(bg_color)
        
        # Update and draw animations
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
