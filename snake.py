import pygame
import math
from utils import *

class Snake:
    def __init__(self):
        # Start in the middle of the screen
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2
        
        # Initialize snake body (list of grid positions)
        self.body = []
        for i in range(INITIAL_SNAKE_LENGTH):
            self.body.append((start_x - i, start_y))
        
        # Current direction
        self.direction = RIGHT
        self.next_direction = RIGHT
        
        # Growth flag
        self.grow = False
        
        # Visual effects
        self.animation_timer = 0
        
        # Bubble effects
        self.bubble_timer = 0
        self.bubble_visible = False
        self.bubble_scale = 0
        self.food_count = 0
    
    def move(self):
        """Move the snake in the current direction"""
        # Update direction (prevents immediate reversal)
        if self.next_direction != (-self.direction[0], -self.direction[1]):
            self.direction = self.next_direction
        
        # Calculate new head position
        head = self.body[0]
        new_head = (head[0] + self.direction[0], head[1] + self.direction[1])
        
        # Add new head
        self.body.insert(0, new_head)
        
        # Remove tail if not growing
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
        
        # Update animation timer
        self.animation_timer += 1
        
        # Update bubble effects
        self.update_bubble()
    
    def update_bubble(self):
        """Update bubble animation"""
        if self.bubble_visible:
            self.bubble_timer += 1
            self.bubble_scale = min(1.0, self.bubble_timer / 30.0)  # 30 frames to full size
            
            if self.bubble_timer > 60:  # Show for 60 frames
                self.bubble_visible = False
                self.bubble_timer = 0
                self.bubble_scale = 0
    
    def show_bubble(self):
        """Show bubble effect after eating food"""
        self.food_count += 1
        if self.food_count % 5 == 0:  # Every 5 food
            self.bubble_visible = True
            self.bubble_timer = 0
            self.bubble_scale = 0
    
    def change_direction(self, new_direction):
        """Change the snake's direction"""
        self.next_direction = new_direction
    
    def grow_snake(self):
        """Make the snake grow on next move"""
        self.grow = True
        self.show_bubble()
    
    def check_wall_collision(self):
        """Check if snake hit the walls"""
        head = self.body[0]
        return (head[0] < 0 or head[0] >= GRID_WIDTH or 
                head[1] < 0 or head[1] >= GRID_HEIGHT)
    
    def check_self_collision(self):
        """Check if snake hit itself"""
        head = self.body[0]
        return head in self.body[1:]
    
    def check_collision(self):
        """Check all types of collisions"""
        return self.check_wall_collision() or self.check_self_collision()
    
    def get_head_position(self):
        """Get the position of the snake's head"""
        return self.body[0]
    
    def get_segment_color(self, index):
        """Get color for a specific segment based on position and animation"""
        if index == 0:  # Head
            # Animated head color with more vibrant effect
            pulse = abs(math.sin(self.animation_timer * 0.3)) * 80
            return (0, 255 - pulse, 0)
        else:  # Body segments
            # Gradient from head to tail
            intensity = max(100, 255 - (index * 15))
            return (0, intensity, 0)
    
    def draw(self, surface):
        """Draw the snake on the screen with enhanced visuals"""
        for i, segment in enumerate(self.body):
            pixel_pos = grid_to_pixel(segment)
            rect = pygame.Rect(pixel_pos[0], pixel_pos[1], GRID_SIZE, GRID_SIZE)
            
            # Get color for this segment
            segment_color = self.get_segment_color(i)
            
            # Draw main segment
            pygame.draw.rect(surface, segment_color, rect)
            
            # Draw border
            border_color = DARK_GREEN if i == 0 else (0, max(50, segment_color[1] - 100), 0)
            pygame.draw.rect(surface, border_color, rect, 2)
            
            # Draw enhanced head
            if i == 0:
                self.draw_enhanced_head(surface, pixel_pos)
        
        # Draw bubble effect
        if self.bubble_visible:
            self.draw_bubble(surface)
    
    def draw_enhanced_head(self, surface, head_pos):
        """Draw an enhanced snake head with better details"""
        center_x = head_pos[0] + GRID_SIZE // 2
        center_y = head_pos[1] + GRID_SIZE // 2
        
        # Draw larger, more detailed head
        head_radius = GRID_SIZE // 2 - 1
        pygame.draw.circle(surface, DARK_GREEN, (center_x, center_y), head_radius)
        pygame.draw.circle(surface, GREEN, (center_x, center_y), head_radius - 2)
        
        # Draw eyes with better positioning
        eye_size = 4
        eye_offset = 5
        
        # Calculate eye positions based on direction
        if self.direction == RIGHT:
            left_eye = (center_x + 3, center_y - 3)
            right_eye = (center_x + 3, center_y + 3)
        elif self.direction == LEFT:
            left_eye = (center_x - 3, center_y - 3)
            right_eye = (center_x - 3, center_y + 3)
        elif self.direction == UP:
            left_eye = (center_x - 3, center_y - 3)
            right_eye = (center_x + 3, center_y - 3)
        else:  # DOWN
            left_eye = (center_x - 3, center_y + 3)
            right_eye = (center_x + 3, center_y + 3)
        
        # Draw eyes with better detail
        pygame.draw.circle(surface, WHITE, left_eye, eye_size)
        pygame.draw.circle(surface, WHITE, right_eye, eye_size)
        pygame.draw.circle(surface, BLACK, left_eye, eye_size - 1)
        pygame.draw.circle(surface, BLACK, right_eye, eye_size - 1)
        
        # Draw pupils
        pygame.draw.circle(surface, WHITE, left_eye, 1)
        pygame.draw.circle(surface, WHITE, right_eye, 1)
        
        # Draw tongue
        tongue_length = 6
        if self.direction == RIGHT:
            tongue_start = (center_x + head_radius - 2, center_y)
            tongue_end = (center_x + head_radius + tongue_length, center_y)
        elif self.direction == LEFT:
            tongue_start = (center_x - head_radius + 2, center_y)
            tongue_end = (center_x - head_radius - tongue_length, center_y)
        elif self.direction == UP:
            tongue_start = (center_x, center_y - head_radius + 2)
            tongue_end = (center_x, center_y - head_radius - tongue_length)
        else:  # DOWN
            tongue_start = (center_x, center_y + head_radius - 2)
            tongue_end = (center_x, center_y + head_radius + tongue_length)
        
        pygame.draw.line(surface, RED, tongue_start, tongue_end, 2)
    
    def draw_bubble(self, surface):
        """Draw bubble effect around the snake head"""
        if not self.bubble_visible:
            return
        
        head_pos = grid_to_pixel(self.body[0])
        center_x = head_pos[0] + GRID_SIZE // 2
        center_y = head_pos[1] + GRID_SIZE // 2
        
        # Calculate bubble size based on scale
        base_radius = GRID_SIZE * 2
        bubble_radius = int(base_radius * self.bubble_scale)
        
        if bubble_radius > 0:
            # Draw bubble outline
            pygame.draw.circle(surface, WHITE, (center_x, center_y), bubble_radius, 3)
            
            # Draw bubble fill with transparency effect
            bubble_surface = pygame.Surface((bubble_radius * 2, bubble_radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(bubble_surface, (255, 255, 255, 50), (bubble_radius, bubble_radius), bubble_radius)
            surface.blit(bubble_surface, (center_x - bubble_radius, center_y - bubble_radius))
            
            # Draw "5" text in bubble
            if self.bubble_scale > 0.5:
                font = pygame.font.Font(None, 36)
                text_surface = font.render("5", True, BLACK)
                text_rect = text_surface.get_rect(center=(center_x, center_y))
                surface.blit(text_surface, text_rect)
