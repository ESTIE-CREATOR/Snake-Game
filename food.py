import pygame
import math
from utils import *

class Food:
    def __init__(self):
        self.position = get_random_position()
        self.animation_timer = 0
        self.pulse_effect = 0
        self.food_count = 0
        self.is_special_food = False
    
    def spawn(self, snake_body, food_count=0):
        """Spawn food at a random position not occupied by the snake"""
        self.food_count = food_count
        self.is_special_food = (food_count > 0 and food_count % 5 == 0)
        
        while True:
            new_position = get_random_position()
            if new_position not in snake_body:
                self.position = new_position
                self.animation_timer = 0
                break
    
    def get_position(self):
        """Get the current position of the food"""
        return self.position
    
    def check_collision(self, snake_head):
        """Check if the snake's head collides with the food"""
        return self.position == snake_head
    
    def update_animation(self):
        """Update animation effects"""
        self.animation_timer += 1
        self.pulse_effect = abs(math.sin(self.animation_timer * 0.3)) * 50
    
    def draw(self, surface):
        """Draw the food on the screen with enhanced visuals"""
        self.update_animation()
        
        pixel_pos = grid_to_pixel(self.position)
        center_x = pixel_pos[0] + GRID_SIZE // 2
        center_y = pixel_pos[1] + GRID_SIZE // 2
        
        # Choose food color based on type
        if self.is_special_food:
            # White special food (every 5th food)
            food_color = WHITE
            glow_color = (255, 255, 255, 60)
            border_color = YELLOW
            sparkle_color = YELLOW
        else:
            # Regular red food
            food_color = (255, 255 - self.pulse_effect, 255 - self.pulse_effect)
            glow_color = (255, 0, 0, 30)
            border_color = WHITE
            sparkle_color = YELLOW
        
        # Draw pulsing glow effect
        glow_radius = GRID_SIZE // 2 + self.pulse_effect // 10
        glow_surface = pygame.Surface((GRID_SIZE * 2, GRID_SIZE * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow_surface, glow_color, (GRID_SIZE, GRID_SIZE), glow_radius)
        surface.blit(glow_surface, (pixel_pos[0] - GRID_SIZE // 2, pixel_pos[1] - GRID_SIZE // 2))
        
        # Draw main food circle
        food_radius = GRID_SIZE // 2 - 2
        pygame.draw.circle(surface, food_color, (center_x, center_y), food_radius)
        
        # Draw border
        pygame.draw.circle(surface, border_color, (center_x, center_y), food_radius, 2)
        
        # Draw sparkle effect
        sparkle_angle = self.animation_timer * 0.5
        sparkle_radius = food_radius + 3
        sparkle_x = center_x + int(math.cos(sparkle_angle) * sparkle_radius)
        sparkle_y = center_y + int(math.sin(sparkle_angle) * sparkle_radius)
        pygame.draw.circle(surface, sparkle_color, (sparkle_x, sparkle_y), 2)
        
        # Draw special indicator for special food
        if self.is_special_food:
            # Draw "5" indicator
            font = pygame.font.Font(None, 20)
            text_surface = font.render("5", True, BLACK)
            text_rect = text_surface.get_rect(center=(center_x, center_y))
            surface.blit(text_surface, text_rect)
            
            # Draw additional sparkles for special food
            for i in range(3):
                angle = sparkle_angle + (i * 2 * math.pi / 3)
                sparkle_x = center_x + int(math.cos(angle) * (sparkle_radius + 5))
                sparkle_y = center_y + int(math.sin(angle) * (sparkle_radius + 5))
                pygame.draw.circle(surface, YELLOW, (sparkle_x, sparkle_y), 1)
