import pygame
import sys
import json
import os
from snake import Snake
from food import Food
from utils import *

class SnakeGame:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()  # Initialize audio system
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game - Classic Edition")
        self.clock = pygame.time.Clock()
        
        # Game objects
        self.snake = Snake()
        self.food = Food()
        
        # Sound system
        self.sound_manager = SoundManager()
        
        # Game state
        self.state = MENU
        self.score = 0
        self.high_score = self.load_high_score()
        self.running = True
        self.paused = False
        self.food_count = 0
        
        # UI elements
        self.buttons = {}
        self.setup_buttons()
        
        # Sound menu
        self.volume_dragging = False
        
        # Theme mode
        self.dark_mode = True
        
        # Level system
        self.current_level = DEFAULT_LEVEL
        self.game_fps = LEVELS[DEFAULT_LEVEL]['fps']
        
        # Settings menu scroll
        self.settings_scroll_offset = 0
        
        # Initialize game
        self.reset_game()
    
    def setup_buttons(self):
        """Setup button positions and properties"""
        center_x = WINDOW_WIDTH // 2
        center_y = WINDOW_HEIGHT // 2
        
        self.buttons = {
            'play': {'text': 'Play Game', 'x': center_x, 'y': center_y - 60},
            'sound': {'text': 'Sound Settings', 'x': center_x, 'y': center_y},
            'quit': {'text': 'Quit', 'x': center_x, 'y': center_y + 60},
            'resume': {'text': 'Resume', 'x': center_x, 'y': center_y - 40},
            'restart': {'text': 'Restart', 'x': center_x, 'y': center_y + 20},
            'menu': {'text': 'Main Menu', 'x': center_x, 'y': center_y + 80},
            'back': {'text': 'Back', 'x': center_x, 'y': center_y + 120}
        }
    
    def load_high_score(self):
        """Load high score from file"""
        try:
            if os.path.exists('high_score.json'):
                with open('high_score.json', 'r') as f:
                    data = json.load(f)
                    return data.get('high_score', 0)
        except:
            pass
        return 0
    
    def save_high_score(self):
        """Save high score to file"""
        try:
            with open('high_score.json', 'w') as f:
                json.dump({'high_score': self.high_score}, f)
        except:
            pass
    
    def reset_game(self):
        """Reset game to initial state"""
        self.snake = Snake()
        self.food = Food()
        self.food_count = 0
        self.food.spawn(self.snake.body, self.food_count)
        self.score = 0
        self.paused = False
    
    def handle_events(self):
        """Handle all pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    self.handle_mouse_click(event.pos)
            
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:  # Left click release
                    self.volume_dragging = False
            
            elif event.type == pygame.MOUSEWHEEL:
                # Handle mouse wheel scrolling in settings menu
                if self.state == SETTINGS_MENU:
                    if hasattr(self, 'settings_menu_info'):
                        items = self.settings_menu_info['items']
                        if event.y > 0:  # Scroll up
                            self.settings_scroll_offset = max(0, self.settings_scroll_offset - 60)
                        elif event.y < 0:  # Scroll down
                            max_scroll = max(0, (len(items) - 6) * 60)
                            self.settings_scroll_offset = min(max_scroll, self.settings_scroll_offset + 60)
    
    def handle_keydown(self, key):
        """Handle keyboard input"""
        if self.state == MENU:
            if key == pygame.K_RETURN:
                self.start_game()
            elif key == pygame.K_ESCAPE:
                self.running = False
        
        elif self.state == PLAYING:
            if key == pygame.K_ESCAPE:
                self.pause_game()
            elif key == pygame.K_p:
                self.pause_game()
            else:
                # Movement controls
                if key == pygame.K_UP or key == pygame.K_w:
                    self.snake.change_direction(UP)
                elif key == pygame.K_DOWN or key == pygame.K_s:
                    self.snake.change_direction(DOWN)
                elif key == pygame.K_LEFT or key == pygame.K_a:
                    self.snake.change_direction(LEFT)
                elif key == pygame.K_RIGHT or key == pygame.K_d:
                    self.snake.change_direction(RIGHT)
        
        elif self.state == PAUSED:
            if key == pygame.K_ESCAPE:
                self.resume_game()
            elif key == pygame.K_p:
                self.resume_game()
            elif key == pygame.K_r:
                self.restart_game_from_pause()
        
        elif self.state == GAME_OVER:
            if key == pygame.K_SPACE:
                self.start_game()
            elif key == pygame.K_ESCAPE:
                self.state = MENU
        
        elif self.state == SETTINGS_MENU:
            if key == pygame.K_ESCAPE:
                self.state = MENU
            elif key == pygame.K_UP:
                # Scroll up
                self.settings_scroll_offset = max(0, self.settings_scroll_offset - 60)
            elif key == pygame.K_DOWN:
                # Scroll down
                if hasattr(self, 'settings_menu_info'):
                    items = self.settings_menu_info['items']
                    max_scroll = max(0, (len(items) - 6) * 60)  # 6 visible items
                    self.settings_scroll_offset = min(max_scroll, self.settings_scroll_offset + 60)
    
    def handle_mouse_click(self, pos):
        """Handle mouse clicks on buttons"""
        if self.state == MENU:
            # Check main menu buttons with new positions
            center_x = WINDOW_WIDTH // 2
            if self.is_button_clicked_at_position(pos, center_x, 320):  # Play Game
                self.start_game()
            elif self.is_button_clicked_at_position(pos, center_x, 390):  # Settings
                self.state = SETTINGS_MENU
            elif self.is_button_clicked_at_position(pos, center_x, 460):  # Quit
                self.running = False
        
        elif self.state == PAUSED:
            # Check pause menu buttons with new positions
            center_x = WINDOW_WIDTH // 2
            if self.is_button_clicked_at_position(pos, center_x, 280):  # Resume
                self.resume_game()
            elif self.is_button_clicked_at_position(pos, center_x, 350):  # Restart
                self.restart_game_from_pause()
            elif self.is_button_clicked_at_position(pos, center_x, 420):  # Main Menu
                self.state = MENU
        
        elif self.state == GAME_OVER:
            # Check game over buttons with new positions
            center_x = WINDOW_WIDTH // 2
            if self.is_button_clicked_at_position(pos, center_x, 410):  # Play Again
                self.start_game()
            elif self.is_button_clicked_at_position(pos, center_x, 480):  # Main Menu
                self.state = MENU
        
        elif self.state == SETTINGS_MENU:
            # Handle settings menu clicks
            if hasattr(self, 'settings_menu_info'):
                menu_info = self.settings_menu_info
                items = menu_info['items']
                menu_start_y = menu_info['menu_start_y']
                item_height = menu_info['item_height']
                
                # Check if click is in menu area
                click_y = pos[1]
                if menu_start_y <= click_y <= menu_start_y + 400:  # Menu area
                    # Calculate which item was clicked
                    relative_y = click_y - menu_start_y + self.settings_scroll_offset
                    item_index = int(relative_y // item_height)
                    
                    if 0 <= item_index < len(items):
                        item = items[item_index]
                        if item.get('type') == 'button':
                            # Handle button clicks
                            if item['text'] == 'Toggle Sound':
                                self.sound_manager.toggle_sound()
                            elif item['text'] == 'Easy':
                                self.current_level = 'easy'
                                self.game_fps = LEVELS['easy']['fps']
                            elif item['text'] == 'Moderate':
                                self.current_level = 'moderate'
                                self.game_fps = LEVELS['moderate']['fps']
                            elif item['text'] == 'Hard':
                                self.current_level = 'hard'
                                self.game_fps = LEVELS['hard']['fps']
                            elif item['text'] == 'Toggle Theme':
                                self.dark_mode = not self.dark_mode
                            elif item['text'] == 'Back to Main Menu':
                                self.state = MENU
    
    def is_button_clicked(self, button_name, pos):
        """Check if a button was clicked"""
        if button_name in self.buttons:
            button = self.buttons[button_name]
            button_rect = pygame.Rect(button['x'] - BUTTON_WIDTH//2, 
                                    button['y'] - BUTTON_HEIGHT//2, 
                                    BUTTON_WIDTH, BUTTON_HEIGHT)
            return button_rect.collidepoint(pos)
        return False

    def is_button_clicked_at_position(self, pos, center_x, y_offset):
        """Check if a button was clicked at a specific position"""
        button_rect = pygame.Rect(center_x - BUTTON_WIDTH//2, y_offset - BUTTON_HEIGHT//2, BUTTON_WIDTH, BUTTON_HEIGHT)
        return button_rect.collidepoint(pos)
    
    def start_game(self):
        """Start a new game"""
        self.reset_game()
        self.state = PLAYING
    
    def pause_game(self):
        """Pause the game"""
        if self.state == PLAYING:
            self.state = PAUSED
    
    def resume_game(self):
        """Resume the game"""
        if self.state == PAUSED:
            self.state = PLAYING
    
    def restart_game_from_pause(self):
        """Restart game from pause menu"""
        self.reset_game()
        self.state = PLAYING
    
    def update_game(self):
        """Update game logic"""
        if self.state == PLAYING:
            # Move snake
            self.snake.move()
            
            # Check collision with food
            if self.food.check_collision(self.snake.get_head_position()):
                # Play eating sound
                self.sound_manager.play_eat_sound()
                
                # Add score: 50 points (5 marks) for special food, 10 points (1 mark) for regular food
                if self.food.is_special_food:
                    self.score += 50  # 5 marks for big circle
                else:
                    self.score += 10  # 1 mark for small circle
                
                self.food_count += 1
                self.snake.grow_snake()
                self.food.spawn(self.snake.body, self.food_count)
                
                # Update high score
                if self.score > self.high_score:
                    self.high_score = self.score
                    self.save_high_score()
            
            # Check collision with walls or self
            if self.snake.check_collision():
                # Play game over sound
                self.sound_manager.play_game_over_sound()
                self.state = GAME_OVER
    
    def draw_menu(self):
        """Draw the main menu"""
        # Get current theme colors
        theme = DARK_MODE if self.dark_mode else LIGHT_MODE
        
        # Background
        self.screen.fill(theme['menu_bg'])
        
        # Title
        draw_text(self.screen, "SNAKE GAME", 72, WINDOW_WIDTH//2, 100, YELLOW)
        draw_text(self.screen, "Classic Edition", 36, WINDOW_WIDTH//2, 150, CYAN)
        
        # High score
        draw_text(self.screen, f"High Score: {self.high_score}", 28, WINDOW_WIDTH//2, 200, theme['text_color'])
        
        # Current level display
        current_level_info = LEVELS[self.current_level]
        draw_text(self.screen, f"Level: {current_level_info['name']}", 24, WINDOW_WIDTH//2, 240, CYAN)
        
        # Buttons - simplified layout
        draw_button(self.screen, "Play Game", WINDOW_WIDTH//2, 320)
        draw_button(self.screen, "Settings", WINDOW_WIDTH//2, 390)
        draw_button(self.screen, "Quit", WINDOW_WIDTH//2, 460)
        
        # Instructions
        draw_text(self.screen, "Use arrow keys or WASD to move", 20, WINDOW_WIDTH//2, 520, theme['text_color'])
        draw_text(self.screen, "P to pause, ESC to quit", 20, WINDOW_WIDTH//2, 540, theme['text_color'])
        draw_text(self.screen, "Classic Snake sounds enabled!", 18, WINDOW_WIDTH//2, 560, GREEN)
    
    def draw_game(self):
        """Draw the game screen"""
        # Background
        self.screen.fill(BLACK)
        
        # Draw grid lines
        for x in range(0, WINDOW_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, (20, 20, 20), (x, 0), (x, WINDOW_HEIGHT))
        for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, (20, 20, 20), (0, y), (WINDOW_WIDTH, y))
        
        # Draw game objects
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        
        # Draw score panel
        draw_score_panel(self.screen, self.score, self.high_score)
        
        # Draw food counter and level
        draw_text(self.screen, f"Food: {self.food_count}", 20, 100, 60, WHITE)
        current_level_info = LEVELS[self.current_level]
        draw_text(self.screen, f"Level: {current_level_info['name']}", 20, 100, 90, CYAN)
        
        # Draw controls
        draw_text(self.screen, "P: Pause | ESC: Menu", 18, 100, WINDOW_HEIGHT - 30, LIGHT_GRAY)
    
    def draw_pause_menu(self):
        """Draw the pause menu overlay"""
        # Semi-transparent overlay
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Pause text
        draw_text(self.screen, "GAME PAUSED", 48, WINDOW_WIDTH//2, 200, YELLOW)
        
        # Buttons - positioned with proper spacing
        draw_button(self.screen, "Resume", WINDOW_WIDTH//2, 280)
        draw_button(self.screen, "Restart", WINDOW_WIDTH//2, 350)
        draw_button(self.screen, "Main Menu", WINDOW_WIDTH//2, 420)
    
    def draw_game_over(self):
        """Draw the game over screen"""
        # Get current theme colors
        theme = DARK_MODE if self.dark_mode else LIGHT_MODE
        
        # Background
        self.screen.fill(theme['menu_bg'])
        
        # Game over text
        draw_text(self.screen, "GAME OVER", 72, WINDOW_WIDTH//2, 120, RED)
        
        # Score display
        draw_text(self.screen, f"Final Score: {self.score}", 48, WINDOW_WIDTH//2, 200, theme['text_color'])
        draw_text(self.screen, f"Food Eaten: {self.food_count}", 36, WINDOW_WIDTH//2, 250, CYAN)
        current_level_info = LEVELS[self.current_level]
        draw_text(self.screen, f"Level: {current_level_info['name']}", 32, WINDOW_WIDTH//2, 290, CYAN)
        if self.score == self.high_score:
            draw_text(self.screen, "NEW HIGH SCORE!", 36, WINDOW_WIDTH//2, 330, YELLOW)
        else:
            draw_text(self.screen, f"High Score: {self.high_score}", 36, WINDOW_WIDTH//2, 330, CYAN)
        
        # Buttons - positioned lower to avoid overlap
        draw_button(self.screen, "Play Again", WINDOW_WIDTH//2, 410)
        draw_button(self.screen, "Main Menu", WINDOW_WIDTH//2, 480)
        
        # Instructions - positioned at the bottom
        draw_text(self.screen, "SPACE: Play Again | ESC: Main Menu", 20, WINDOW_WIDTH//2, 550, theme['text_color'])
    
    def draw_settings_menu(self):
        """Draw the settings menu with scrollable content"""
        # Get current theme colors
        theme = DARK_MODE if self.dark_mode else LIGHT_MODE
        
        # Create settings menu items
        settings_items = [
            {'type': 'text', 'text': 'GAME SETTINGS', 'size': 36, 'color': YELLOW},
            {'type': 'text', 'text': '', 'size': 20},  # Spacer
            
            # Sound Settings Section
            {'type': 'text', 'text': 'SOUND SETTINGS', 'size': 24, 'color': CYAN},
            {'type': 'text', 'text': f"Sound: {'ON' if self.sound_manager.enabled else 'OFF'}", 'size': 20, 'color': GREEN if self.sound_manager.enabled else RED},
            {'type': 'text', 'text': f"Volume: {int(self.sound_manager.volume * 100)}%", 'size': 20, 'color': theme['text_color']},
            {'type': 'button', 'text': 'Toggle Sound', 'color': GREEN if self.sound_manager.enabled else RED},
            {'type': 'text', 'text': '', 'size': 20},  # Spacer
            
            # Level Settings Section
            {'type': 'text', 'text': 'LEVEL SETTINGS', 'size': 24, 'color': CYAN},
            {'type': 'text', 'text': f"Current Level: {LEVELS[self.current_level]['name']}", 'size': 20, 'color': theme['text_color']},
            {'type': 'text', 'text': f"Speed: {LEVELS[self.current_level]['description']}", 'size': 18, 'color': theme['text_color']},
            {'type': 'button', 'text': 'Easy', 'color': GREEN if self.current_level == 'easy' else BUTTON_COLOR},
            {'type': 'button', 'text': 'Moderate', 'color': GREEN if self.current_level == 'moderate' else BUTTON_COLOR},
            {'type': 'button', 'text': 'Hard', 'color': GREEN if self.current_level == 'hard' else BUTTON_COLOR},
            {'type': 'text', 'text': '', 'size': 20},  # Spacer
            
            # Theme Settings Section
            {'type': 'text', 'text': 'THEME SETTINGS', 'size': 24, 'color': CYAN},
            {'type': 'text', 'text': f"Theme: {'Dark' if self.dark_mode else 'Light'}", 'size': 20, 'color': theme['text_color']},
            {'type': 'button', 'text': 'Toggle Theme', 'color': BUTTON_COLOR},
            {'type': 'text', 'text': '', 'size': 20},  # Spacer
            
            # Back button
            {'type': 'button', 'text': 'Back to Main Menu', 'color': BUTTON_COLOR},
        ]
        
        # Draw scrollable menu
        visible_items, item_height = draw_scrollable_menu(
            self.screen, "SETTINGS", settings_items, 
            self.settings_scroll_offset, 400, theme
        )
        
        # Store menu info for click handling
        self.settings_menu_info = {
            'items': settings_items,
            'visible_items': visible_items,
            'item_height': item_height,
            'menu_start_y': 150
        }
    
    def draw(self):
        """Draw the current screen based on game state"""
        if self.state == MENU:
            self.draw_menu()
        elif self.state == PLAYING:
            self.draw_game()
        elif self.state == PAUSED:
            self.draw_game()  # Draw game first
            self.draw_pause_menu()  # Then overlay pause menu
        elif self.state == GAME_OVER:
            self.draw_game_over()
        elif self.state == SETTINGS_MENU:
            self.draw_settings_menu()
        
        # Update display
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        while self.running:
            self.handle_events()
            self.update_game()
            self.draw()
            self.clock.tick(self.game_fps)
        
        pygame.quit()
        sys.exit()

def main():
    """Entry point of the game"""
    game = SnakeGame()
    game.run()

if __name__ == "__main__":
    main()
