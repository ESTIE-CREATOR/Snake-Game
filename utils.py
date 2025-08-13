import pygame
import random
import os
import math

# Game constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE

# Colors (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
DARK_GRAY = (64, 64, 64)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)

# UI Colors
BUTTON_COLOR = (70, 130, 180)
BUTTON_HOVER_COLOR = (100, 160, 210)
BUTTON_TEXT_COLOR = WHITE
MENU_BG_COLOR = (20, 20, 40)
PANEL_BG_COLOR = (40, 40, 60)

# Light/Dark mode colors
LIGHT_MODE = {
    'menu_bg': (240, 240, 250),
    'panel_bg': (220, 220, 230),
    'text_color': (50, 50, 50),
    'button_color': (70, 130, 180),
    'button_hover': (100, 160, 210),
    'button_text': WHITE
}

DARK_MODE = {
    'menu_bg': (20, 20, 40),
    'panel_bg': (40, 40, 60),
    'text_color': WHITE,
    'button_color': (70, 130, 180),
    'button_hover': (100, 160, 210),
    'button_text': WHITE
}

# Game settings
FPS = 10
INITIAL_SNAKE_LENGTH = 3

# Level/Speed settings
LEVELS = {
    'easy': {'name': 'Easy', 'fps': 8, 'description': 'Slow and steady'},
    'moderate': {'name': 'Moderate', 'fps': 12, 'description': 'Balanced speed'},
    'hard': {'name': 'Hard', 'fps': 18, 'description': 'Fast and challenging'}
}
DEFAULT_LEVEL = 'moderate'

# UI settings
BUTTON_WIDTH = 200
BUTTON_HEIGHT = 50
BUTTON_MARGIN = 20

# Sound settings
SOUND_ENABLED = True
SOUND_VOLUME = 0.5

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Game states
MENU = "menu"
PLAYING = "playing"
PAUSED = "paused"
GAME_OVER = "game_over"
SOUND_MENU = "sound_menu"
LEVELS_MENU = "levels_menu"
SETTINGS_MENU = "settings_menu"

# Sound manager
class SoundManager:
    def __init__(self):
        self.sounds = {}
        self.volume = SOUND_VOLUME
        self.enabled = SOUND_ENABLED
        self.load_sounds()
    
    def load_sounds(self):
        """Load all game sounds"""
        try:
            # Create authentic Snake game sounds
            self.create_classic_eating_sound()
            self.create_classic_game_over_sound()
            print("Classic Snake sounds loaded successfully!")
        except Exception as e:
            print(f"Could not load sounds: {e}")
            self.enabled = False
    
    def create_classic_eating_sound(self):
        """Create the classic Snake eating sound (high-pitch beep)"""
        try:
            # Classic Snake eating sound: high-pitch beep
            sample_rate = 44100
            duration = 0.08  # 80ms - classic duration
            frequency = 1000  # 1kHz - classic frequency
            
            # Generate square wave for that classic beep sound
            samples = int(sample_rate * duration)
            sound_data = []
            
            for i in range(samples):
                # Square wave for classic beep
                t = i / sample_rate
                wave = 1.0 if math.sin(2 * math.pi * frequency * t) > 0 else -1.0
                value = int(32767 * 0.25 * wave)  # Lower volume for classic feel
                sound_data.append(value)
            
            # Convert to bytes and create sound
            import array
            sound_bytes = array.array('h', sound_data).tobytes()
            self.sounds['eat'] = pygame.mixer.Sound(buffer=sound_bytes)
            self.sounds['eat'].set_volume(self.volume)
            
        except Exception as e:
            print(f"Could not create eating sound: {e}")
    
    def create_classic_game_over_sound(self):
        """Create the classic Snake game over sound (descending tones)"""
        try:
            # Classic Snake game over: descending beep sequence
            sample_rate = 44100
            duration = 0.4  # 400ms total
            frequencies = [800, 600, 400]  # Descending frequencies
            tone_duration = duration / len(frequencies)
            
            sound_data = []
            
            for freq in frequencies:
                samples_per_tone = int(sample_rate * tone_duration)
                
                for i in range(samples_per_tone):
                    t = i / sample_rate
                    # Square wave for classic feel
                    wave = 1.0 if math.sin(2 * math.pi * freq * t) > 0 else -1.0
                    value = int(32767 * 0.3 * wave)
                    sound_data.append(value)
            
            # Convert to bytes and create sound
            import array
            sound_bytes = array.array('h', sound_data).tobytes()
            self.sounds['game_over'] = pygame.mixer.Sound(buffer=sound_bytes)
            self.sounds['game_over'].set_volume(self.volume)
            
        except Exception as e:
            print(f"Could not create game over sound: {e}")
    
    def set_volume(self, volume):
        """Set volume for all sounds"""
        self.volume = max(0.0, min(1.0, volume))
        for sound in self.sounds.values():
            sound.set_volume(self.volume)
    
    def toggle_sound(self):
        """Toggle sound on/off"""
        self.enabled = not self.enabled
    
    def play_sound(self, sound_name):
        """Play a sound by name"""
        if self.enabled and sound_name in self.sounds:
            try:
                self.sounds[sound_name].play()
            except:
                pass
    
    def play_eat_sound(self):
        """Play classic eating sound"""
        self.play_sound('eat')
    
    def play_game_over_sound(self):
        """Play classic game over sound"""
        self.play_sound('game_over')

def get_random_position():
    """Generate a random position on the grid"""
    x = random.randint(0, GRID_WIDTH - 1)
    y = random.randint(0, GRID_HEIGHT - 1)
    return (x, y)

def draw_text(surface, text, size, x, y, color=WHITE, font_name=None):
    """Draw text on the screen"""
    if font_name:
        try:
            font = pygame.font.Font(font_name, size)
        except:
            font = pygame.font.Font(None, size)
    else:
        font = pygame.font.Font(None, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.center = (x, y)
    surface.blit(text_surface, text_rect)

def draw_button(surface, text, x, y, width=BUTTON_WIDTH, height=BUTTON_HEIGHT, 
                color=BUTTON_COLOR, hover_color=BUTTON_HOVER_COLOR, text_color=BUTTON_TEXT_COLOR):
    """Draw a button and return if it's being hovered"""
    mouse_pos = pygame.mouse.get_pos()
    button_rect = pygame.Rect(x - width//2, y - height//2, width, height)
    
    # Check if mouse is hovering over button
    is_hovered = button_rect.collidepoint(mouse_pos)
    
    # Draw button with appropriate color
    button_color = hover_color if is_hovered else color
    pygame.draw.rect(surface, button_color, button_rect)
    pygame.draw.rect(surface, WHITE, button_rect, 2)
    
    # Draw text
    draw_text(surface, text, 32, x, y, text_color)
    
    return is_hovered

def draw_slider(surface, x, y, width, value, min_val=0, max_val=1, label="", text_color=WHITE):
    """Draw a volume slider and return if it's being dragged"""
    mouse_pos = pygame.mouse.get_pos()
    mouse_pressed = pygame.mouse.get_pressed()[0]
    
    # Draw label
    if label:
        draw_text(surface, label, 24, x, y - 30, text_color)
    
    # Draw slider background
    slider_rect = pygame.Rect(x - width//2, y - 5, width, 10)
    pygame.draw.rect(surface, DARK_GRAY, slider_rect)
    pygame.draw.rect(surface, WHITE, slider_rect, 2)
    
    # Calculate knob position
    knob_x = x - width//2 + (value - min_val) / (max_val - min_val) * width
    knob_rect = pygame.Rect(knob_x - 8, y - 8, 16, 16)
    
    # Check if mouse is hovering or dragging
    is_hovered = knob_rect.collidepoint(mouse_pos)
    is_dragging = is_hovered and mouse_pressed
    
    # Draw knob
    knob_color = YELLOW if is_hovered or is_dragging else WHITE
    pygame.draw.circle(surface, knob_color, (int(knob_x), y), 8)
    pygame.draw.circle(surface, BLACK, (int(knob_x), y), 8, 2)
    
    # Draw value text
    draw_text(surface, f"{int(value * 100)}%", 20, x, y + 25, text_color)
    
    return is_dragging

def draw_panel(surface, x, y, width, height, color=PANEL_BG_COLOR, border_color=WHITE):
    """Draw a panel with border"""
    panel_rect = pygame.Rect(x, y, width, height)
    pygame.draw.rect(surface, color, panel_rect)
    pygame.draw.rect(surface, border_color, panel_rect, 2)

def grid_to_pixel(grid_pos):
    """Convert grid position to pixel position"""
    return (grid_pos[0] * GRID_SIZE, grid_pos[1] * GRID_SIZE)

def draw_score_panel(surface, score, high_score):
    """Draw a score panel"""
    panel_width = 200
    panel_height = 80
    panel_x = WINDOW_WIDTH - panel_width - 20
    panel_y = 20
    
    draw_panel(surface, panel_x, panel_y, panel_width, panel_height)
    draw_text(surface, f"Score: {score}", 24, panel_x + panel_width//2, panel_y + 25)
    draw_text(surface, f"High Score: {high_score}", 20, panel_x + panel_width//2, panel_y + 55)

def draw_scrollable_menu(surface, title, items, scroll_offset=0, max_height=400, theme_colors=None):
    """Draw a scrollable menu with items"""
    if theme_colors is None:
        theme_colors = DARK_MODE
    
    # Background
    surface.fill(theme_colors['menu_bg'])
    
    # Title
    draw_text(surface, title, 48, WINDOW_WIDTH//2, 80, YELLOW)
    
    # Calculate scrollable area
    menu_start_y = 150
    menu_end_y = menu_start_y + max_height
    item_height = 60
    visible_items = max_height // item_height
    
    # Draw scrollable items
    for i, item in enumerate(items):
        item_y = menu_start_y + (i * item_height) - scroll_offset
        
        # Only draw if item is visible
        if menu_start_y <= item_y <= menu_end_y:
            if item.get('type') == 'button':
                draw_button(surface, item['text'], WINDOW_WIDTH//2, item_y, 
                           color=item.get('color', BUTTON_COLOR),
                           hover_color=item.get('hover_color', BUTTON_HOVER_COLOR))
            elif item.get('type') == 'text':
                draw_text(surface, item['text'], item.get('size', 20), 
                         WINDOW_WIDTH//2, item_y, item.get('color', theme_colors['text_color']))
    
    # Draw scroll indicators if needed
    if len(items) > visible_items:
        # Up arrow
        if scroll_offset > 0:
            draw_text(surface, "▲", 24, WINDOW_WIDTH//2, menu_start_y - 20, YELLOW)
        
        # Down arrow
        if scroll_offset < (len(items) - visible_items) * item_height:
            draw_text(surface, "▼", 24, WINDOW_WIDTH//2, menu_end_y + 20, YELLOW)
    
    return visible_items, item_height
