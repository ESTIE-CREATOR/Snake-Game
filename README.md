# 🐍 Snake Game - Enhanced UI Edition

A modern, feature-rich Snake game built with Python and Pygame, featuring a beautiful user interface and smooth gameplay.

## ✨ Features

### 🎮 Gameplay
- **Classic Snake mechanics** with smooth movement
- **Growing snake** when eating food
- **Collision detection** with walls and self
- **Score tracking** with persistent high scores
- **Multiple difficulty levels** (adjustable speed)

### 🎨 Enhanced UI
- **Main Menu** with beautiful design
- **Pause functionality** with overlay menu
- **Game Over screen** with restart options
- **High score persistence** across sessions
- **Animated snake** with gradient colors and eyes
- **Pulsing food** with glow effects and sparkles
- **Interactive buttons** with hover effects
- **Professional score panel**

### 🎯 Controls
- **Movement**: Arrow keys or WASD
- **Pause**: P key or ESC
- **Menu Navigation**: Mouse clicks or keyboard
- **Restart**: SPACE (game over) or button click
- **Quit**: ESC key

## 🚀 Installation & Setup

1. **Install Python** (3.7 or higher)
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the game**:
   ```bash
   python main.py
   ```

## 🎮 How to Play

1. **Start the game** and click "Play Game" or press ENTER
2. **Control the snake** using arrow keys or WASD
3. **Eat the red food** to grow and increase your score
4. **Avoid hitting** the walls or your own body
5. **Pause anytime** with P key for a break
6. **Try to beat** your high score!

## 🏗️ Project Structure

```
Snake Game/
├── main.py          # Main game loop and UI system
├── snake.py         # Snake class with animations
├── food.py          # Food class with visual effects
├── utils.py         # Utilities, constants, and UI helpers
├── requirements.txt # Python dependencies
├── README.md        # This file
└── high_score.json  # Persistent high score (auto-generated)
```

## 🎨 UI Features

### Main Menu
- Beautiful dark theme with colorful accents
- High score display
- Interactive buttons with hover effects
- Clear instructions

### Game Screen
- Professional score panel with current and high score
- Animated snake with gradient body and animated head
- Pulsing food with glow effects and rotating sparkles
- Grid lines for better visibility
- Control hints at bottom

### Pause Menu
- Semi-transparent overlay
- Resume, restart, and menu options
- Keyboard shortcuts (P, R, ESC)

### Game Over Screen
- Final score display
- New high score celebration
- Quick restart options
- Return to main menu

## 🔧 Customization

### Colors
Edit `utils.py` to change the color scheme:
```python
# UI Colors
BUTTON_COLOR = (70, 130, 180)      # Button background
BUTTON_HOVER_COLOR = (100, 160, 210) # Button hover
MENU_BG_COLOR = (20, 20, 40)       # Menu background
```

### Game Settings
Adjust game parameters in `utils.py`:
```python
FPS = 10                    # Game speed
GRID_SIZE = 20             # Grid cell size
WINDOW_WIDTH = 800         # Window width
WINDOW_HEIGHT = 600        # Window height
```

## 🎯 Future Enhancements

- [ ] Multiple difficulty levels
- [ ] Sound effects and music
- [ ] Power-ups and special food
- [ ] Multiplayer support
- [ ] Level progression
- [ ] Custom themes
- [ ] Mobile touch controls

## 🤝 Contributing

Feel free to contribute by:
- Adding new features
- Improving the UI
- Fixing bugs
- Adding sound effects
- Creating new themes

## 📝 License

This project is open source and available under the MIT License.

---

**Enjoy playing Snake Game - Enhanced UI Edition!** 🐍🎮
