// Game Constants
const GRID_SIZE = 20;
const DIRECTIONS = {
    UP: { x: 0, y: -1 },
    DOWN: { x: 0, y: 1 },
    LEFT: { x: -1, y: 0 },
    RIGHT: { x: 1, y: 0 }
};

const LEVELS = {
    easy: { name: 'Easy', fps: 8, description: 'Slow and steady' },
    moderate: { name: 'Moderate', fps: 12, description: 'Balanced speed' },
    hard: { name: 'Hard', fps: 18, description: 'Fast and challenging' }
};

const COLORS = {
    BLACK: '#000000',
    WHITE: '#FFFFFF',
    GREEN: '#00FF00',
    DARK_GREEN: '#00C800',
    RED: '#FF0000',
    YELLOW: '#FFFF00',
    CYAN: '#00FFFF',
    GRAY: '#808080',
    LIGHT_GRAY: '#C8C8C8'
};

// Game State
class GameState {
    constructor() {
        this.canvas = document.getElementById('game-canvas');
        this.ctx = this.canvas.getContext('2d');
        this.setupCanvas();
        
        this.gridWidth = Math.floor(this.canvas.width / GRID_SIZE);
        this.gridHeight = Math.floor(this.canvas.height / GRID_SIZE);
        
        this.snake = new Snake(this.gridWidth, this.gridHeight);
        this.food = new Food(this.gridWidth, this.gridHeight);
        this.score = 0;
        this.foodCount = 0;
        this.highScore = this.loadHighScore();
        this.currentLevel = 'moderate';
        this.gameSpeed = LEVELS[this.currentLevel].fps;
        this.gameLoop = null;
        this.isPaused = false;
        this.gameState = 'menu'; // menu, playing, paused, gameOver
        
        this.soundEnabled = true;
        this.volume = 0.5;
        this.audioContext = null;
        
        this.touchStartX = 0;
        this.touchStartY = 0;
        
        this.setupEventListeners();
        this.updateUI();
    }
    
    setupCanvas() {
        const container = document.getElementById('game-screen');
        const isMobile = window.innerWidth <= 768;
        
        // Calculate canvas size based on device
        let maxWidth, maxHeight;
        if (isMobile) {
            // Mobile: use more screen space
            maxWidth = window.innerWidth - 20;
            maxHeight = window.innerHeight - (window.innerHeight * 0.4); // Reserve space for UI
        } else {
            // Desktop: maintain aspect ratio
            maxWidth = Math.min(800, window.innerWidth - 40);
            maxHeight = Math.min(600, window.innerHeight - 200);
        }
        
        // Ensure minimum size
        maxWidth = Math.max(maxWidth, 300);
        maxHeight = Math.max(maxHeight, 300);
        
        this.canvas.width = maxWidth;
        this.canvas.height = maxHeight;
        
        // Recalculate grid
        this.gridWidth = Math.floor(this.canvas.width / GRID_SIZE);
        this.gridHeight = Math.floor(this.canvas.height / GRID_SIZE);
        
        // Recalculate grid on resize
        let resizeTimeout;
        window.addEventListener('resize', () => {
            clearTimeout(resizeTimeout);
            resizeTimeout = setTimeout(() => {
                const isMobileNow = window.innerWidth <= 768;
                let newMaxWidth, newMaxHeight;
                
                if (isMobileNow) {
                    newMaxWidth = window.innerWidth - 20;
                    newMaxHeight = window.innerHeight - (window.innerHeight * 0.4);
                } else {
                    newMaxWidth = Math.min(800, window.innerWidth - 40);
                    newMaxHeight = Math.min(600, window.innerHeight - 200);
                }
                
                newMaxWidth = Math.max(newMaxWidth, 300);
                newMaxHeight = Math.max(newMaxHeight, 300);
                
                this.canvas.width = newMaxWidth;
                this.canvas.height = newMaxHeight;
                this.gridWidth = Math.floor(this.canvas.width / GRID_SIZE);
                this.gridHeight = Math.floor(this.canvas.height / GRID_SIZE);
                
                // Update food grid dimensions and respawn if game is running
                if (this.food) {
                    this.food.gridWidth = this.gridWidth;
                    this.food.gridHeight = this.gridHeight;
                    if (this.gameState === 'playing') {
                        this.food.spawn(this.snake.body, this.foodCount);
                    }
                }
            }, 250);
        });
    }
    
    setupEventListeners() {
        // Menu buttons
        document.getElementById('play-btn').addEventListener('click', () => this.startGame());
        document.getElementById('settings-btn').addEventListener('click', () => this.showScreen('settings'));
        document.getElementById('instructions-btn').addEventListener('click', () => this.showScreen('instructions'));
        
        // Game controls
        document.getElementById('pause-btn').addEventListener('click', () => this.togglePause());
        document.getElementById('resume-btn').addEventListener('click', () => this.togglePause());
        document.getElementById('restart-pause-btn').addEventListener('click', () => this.startGame());
        document.getElementById('menu-from-pause-btn').addEventListener('click', () => this.showMenu());
        
        // Game over
        document.getElementById('play-again-btn').addEventListener('click', () => this.startGame());
        document.getElementById('menu-from-gameover-btn').addEventListener('click', () => this.showMenu());
        
        // Settings
        document.getElementById('back-btn').addEventListener('click', () => this.showMenu());
        document.getElementById('back-from-instructions-btn').addEventListener('click', () => this.showMenu());
        
        // Difficulty Level Options
        document.querySelectorAll('.difficulty-option').forEach(btn => {
            btn.addEventListener('click', (e) => {
                document.querySelectorAll('.difficulty-option').forEach(b => b.classList.remove('active'));
                e.currentTarget.classList.add('active');
                this.currentLevel = e.currentTarget.dataset.level;
                this.gameSpeed = LEVELS[this.currentLevel].fps;
                this.updateUI();
            });
        });
        
        // Sound Toggle Checkbox
        const soundCheckbox = document.getElementById('sound-toggle-checkbox');
        if (soundCheckbox) {
            soundCheckbox.addEventListener('change', (e) => {
                this.soundEnabled = e.target.checked;
            });
        }
        
        // Volume Slider
        const volumeSlider = document.getElementById('volume-slider');
        const volumeDisplay = document.getElementById('volume-display');
        if (volumeSlider) {
            volumeSlider.addEventListener('input', (e) => {
                const volumePercent = parseInt(e.target.value);
                this.volume = volumePercent / 100;
                if (volumeDisplay) {
                    volumeDisplay.textContent = `${volumePercent}%`;
                }
            });
            // Initialize volume display
            if (volumeDisplay) {
                volumeDisplay.textContent = `${Math.round(this.volume * 100)}%`;
            }
            volumeSlider.value = Math.round(this.volume * 100);
        }
        
        // Theme Options - Save preference and sync with Telegram
        this.loadThemePreference();
        
        document.querySelectorAll('.theme-option').forEach(btn => {
            btn.addEventListener('click', (e) => {
                document.querySelectorAll('.theme-option').forEach(b => b.classList.remove('active'));
                e.currentTarget.classList.add('active');
                const theme = e.currentTarget.dataset.theme;
                this.setTheme(theme);
            });
        });
        
        // Keyboard controls
        document.addEventListener('keydown', (e) => this.handleKeyDown(e));
        
        // Touch controls
        this.setupTouchControls();
        
        // Direction buttons (mobile)
        document.querySelectorAll('.direction-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const direction = e.target.dataset.direction;
                this.handleDirection(direction);
            });
        });
    }
    
    setupTouchControls() {
        let touchStartX, touchStartY;
        let touchStartTime;
        const minSwipeDistance = 20; // Reduced for better responsiveness
        const maxSwipeTime = 500; // Max time for a swipe (ms)
        
        this.canvas.addEventListener('touchstart', (e) => {
            // Only prevent default if it's a single touch (not multi-touch)
            if (e.touches.length === 1) {
                e.preventDefault();
                touchStartX = e.touches[0].clientX;
                touchStartY = e.touches[0].clientY;
                touchStartTime = Date.now();
            }
        }, { passive: false });
        
        this.canvas.addEventListener('touchmove', (e) => {
            // Prevent scrolling while swiping
            if (e.touches.length === 1 && touchStartX !== null) {
                e.preventDefault();
            }
        }, { passive: false });
        
        this.canvas.addEventListener('touchend', (e) => {
            if (!touchStartX || !touchStartY) return;
            
            e.preventDefault();
            
            const touchEndX = e.changedTouches[0].clientX;
            const touchEndY = e.changedTouches[0].clientY;
            const touchEndTime = Date.now();
            
            const diffX = touchEndX - touchStartX;
            const diffY = touchEndY - touchStartY;
            const swipeTime = touchEndTime - touchStartTime;
            
            // Only register swipe if it's quick enough
            if (swipeTime > maxSwipeTime) {
                touchStartX = null;
                touchStartY = null;
                return;
            }
            
            const absX = Math.abs(diffX);
            const absY = Math.abs(diffY);
            
            // Determine swipe direction
            if (absX > minSwipeDistance || absY > minSwipeDistance) {
                if (absX > absY) {
                    // Horizontal swipe
                    this.handleDirection(diffX > 0 ? 'right' : 'left');
                } else {
                    // Vertical swipe
                    this.handleDirection(diffY > 0 ? 'down' : 'up');
                }
            }
            
            touchStartX = null;
            touchStartY = null;
        }, { passive: false });
        
        // Also enable swipe on the entire game screen (not just canvas)
        const gameScreen = document.getElementById('game-screen');
        if (gameScreen) {
            gameScreen.addEventListener('touchstart', (e) => {
                if (e.touches.length === 1 && e.target === gameScreen) {
                    e.preventDefault();
                    touchStartX = e.touches[0].clientX;
                    touchStartY = e.touches[0].clientY;
                    touchStartTime = Date.now();
                }
            }, { passive: false });
            
            gameScreen.addEventListener('touchend', (e) => {
                if (!touchStartX || !touchStartY) return;
                if (e.target === gameScreen || e.target === this.canvas) {
                    e.preventDefault();
                    
                    const touchEndX = e.changedTouches[0].clientX;
                    const touchEndY = e.changedTouches[0].clientY;
                    const touchEndTime = Date.now();
                    
                    const diffX = touchEndX - touchStartX;
                    const diffY = touchEndY - touchStartY;
                    const swipeTime = touchEndTime - touchStartTime;
                    
                    if (swipeTime > maxSwipeTime) {
                        touchStartX = null;
                        touchStartY = null;
                        return;
                    }
                    
                    const absX = Math.abs(diffX);
                    const absY = Math.abs(diffY);
                    
                    if (absX > minSwipeDistance || absY > minSwipeDistance) {
                        if (absX > absY) {
                            this.handleDirection(diffX > 0 ? 'right' : 'left');
                        } else {
                            this.handleDirection(diffY > 0 ? 'down' : 'up');
                        }
                    }
                    
                    touchStartX = null;
                    touchStartY = null;
                }
            }, { passive: false });
        }
    }
    
    handleKeyDown(e) {
        if (this.gameState === 'menu') {
            if (e.key === 'Enter') {
                this.startGame();
            }
            return;
        }
        
        if (this.gameState === 'playing' || this.gameState === 'paused') {
            if (e.key === 'Escape' || e.key === 'p' || e.key === 'P') {
                this.togglePause();
            }
        }
        
        if (this.gameState === 'playing') {
            if (e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W') {
                this.handleDirection('up');
            } else if (e.key === 'ArrowDown' || e.key === 's' || e.key === 'S') {
                this.handleDirection('down');
            } else if (e.key === 'ArrowLeft' || e.key === 'a' || e.key === 'A') {
                this.handleDirection('left');
            } else if (e.key === 'ArrowRight' || e.key === 'd' || e.key === 'D') {
                this.handleDirection('right');
            }
        }
        
        if (this.gameState === 'gameOver') {
            if (e.key === ' ') {
                this.startGame();
            } else if (e.key === 'Escape') {
                this.showMenu();
            }
        }
    }
    
    handleDirection(direction) {
        if (this.gameState !== 'playing') return;
        
        // Hide swipe hint on first move
        const swipeHint = document.getElementById('swipe-hint');
        if (swipeHint && !swipeHint.classList.contains('hidden')) {
            swipeHint.classList.add('hidden');
        }
        
        const dirMap = {
            'up': DIRECTIONS.UP,
            'down': DIRECTIONS.DOWN,
            'left': DIRECTIONS.LEFT,
            'right': DIRECTIONS.RIGHT
        };
        
        this.snake.changeDirection(dirMap[direction]);
    }
    
    showScreen(screenName) {
        document.querySelectorAll('.screen').forEach(screen => screen.classList.remove('active'));
        
        const screenMap = {
            'menu': 'menu-screen',
            'game': 'game-screen',
            'pause': 'pause-screen',
            'gameOver': 'game-over-screen',
            'settings': 'settings-screen',
            'instructions': 'instructions-screen'
        };
        
        const screenElement = document.getElementById(screenMap[screenName]);
        if (screenElement) {
            screenElement.classList.add('active');
            this.gameState = screenName === 'game' ? 'playing' : screenName;
        }
    }
    
    showMenu() {
        this.stopGame();
        this.showScreen('menu');
        this.updateUI();
    }
    
    startGame() {
        this.snake = new Snake(this.gridWidth, this.gridHeight);
        this.food = new Food(this.gridWidth, this.gridHeight);
        this.food.spawn(this.snake.body, 0);
        this.score = 0;
        this.foodCount = 0;
        this.isPaused = false;
        this.gameState = 'playing';
        
        this.showScreen('game');
        this.updateUI();
        this.startGameLoop();
        
        // Show swipe hint on mobile for first 5 seconds
        if (window.innerWidth <= 768) {
            const swipeHint = document.getElementById('swipe-hint');
            if (swipeHint) {
                swipeHint.classList.remove('hidden');
                setTimeout(() => {
                    if (swipeHint) {
                        swipeHint.classList.add('hidden');
                    }
                }, 5000);
            }
        }
    }
    
    togglePause() {
        if (this.gameState === 'playing') {
            this.isPaused = true;
            this.gameState = 'paused';
            this.showScreen('pause');
        } else if (this.gameState === 'paused') {
            this.isPaused = false;
            this.gameState = 'playing';
            this.showScreen('game');
            this.startGameLoop();
        }
    }
    
    startGameLoop() {
        if (this.gameLoop) {
            clearInterval(this.gameLoop);
        }
        
        const frameTime = 1000 / this.gameSpeed;
        this.gameLoop = setInterval(() => {
            if (!this.isPaused && this.gameState === 'playing') {
                this.update();
                this.draw();
            }
        }, frameTime);
    }
    
    stopGame() {
        if (this.gameLoop) {
            clearInterval(this.gameLoop);
            this.gameLoop = null;
        }
    }
    
    update() {
        this.snake.move();
        
        // Check food collision
        if (this.snake.body[0].x === this.food.position.x && 
            this.snake.body[0].y === this.food.position.y) {
            this.playEatSound();
            
            // Add score: 50 for special food, 10 for regular
            if (this.food.isSpecialFood) {
                this.score += 50;
            } else {
                this.score += 10;
            }
            
            this.foodCount++;
            this.snake.grow();
            this.food.spawn(this.snake.body, this.foodCount);
            
            // Update high score
            if (this.score > this.highScore) {
                this.highScore = this.score;
                this.saveHighScore();
            }
            
            this.updateUI();
        }
        
        // Check collisions
        if (this.snake.checkCollision()) {
            this.gameOver();
        }
    }
    
    draw() {
        // Clear canvas
        this.ctx.fillStyle = COLORS.BLACK;
        this.ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);
        
        // Draw grid
        this.drawGrid();
        
        // Draw food
        this.food.draw(this.ctx, GRID_SIZE);
        
        // Draw snake
        this.snake.draw(this.ctx, GRID_SIZE);
    }
    
    drawGrid() {
        this.ctx.strokeStyle = '#141414';
        this.ctx.lineWidth = 1;
        
        for (let x = 0; x <= this.canvas.width; x += GRID_SIZE) {
            this.ctx.beginPath();
            this.ctx.moveTo(x, 0);
            this.ctx.lineTo(x, this.canvas.height);
            this.ctx.stroke();
        }
        
        for (let y = 0; y <= this.canvas.height; y += GRID_SIZE) {
            this.ctx.beginPath();
            this.ctx.moveTo(0, y);
            this.ctx.lineTo(this.canvas.width, y);
            this.ctx.stroke();
        }
    }
    
    gameOver() {
        this.stopGame();
        this.gameState = 'gameOver';
        
        // Update game over screen
        document.getElementById('final-score').textContent = this.score;
        document.getElementById('final-food-count').textContent = this.foodCount;
        document.getElementById('final-level').textContent = LEVELS[this.currentLevel].name;
        
        const newHighScoreEl = document.getElementById('new-high-score');
        if (this.score === this.highScore && this.score > 0) {
            newHighScoreEl.classList.remove('hidden');
        } else {
            newHighScoreEl.classList.add('hidden');
        }
        
        this.playGameOverSound();
        this.showScreen('gameOver');
    }
    
    updateUI() {
        document.getElementById('score-value').textContent = this.score;
        document.getElementById('food-count').textContent = this.foodCount;
        document.getElementById('game-level').textContent = LEVELS[this.currentLevel].name;
        document.getElementById('high-score-value').textContent = this.highScore;
        document.getElementById('current-level').textContent = LEVELS[this.currentLevel].name;
        
        // Show/hide touch controls on mobile
        const touchControls = document.getElementById('touch-controls');
        if (window.innerWidth <= 768) {
            touchControls.classList.add('visible');
        } else {
            touchControls.classList.remove('visible');
        }
    }
    
    loadHighScore() {
        const saved = localStorage.getItem('snakeHighScore');
        return saved ? parseInt(saved, 10) : 0;
    }
    
    saveHighScore() {
        localStorage.setItem('snakeHighScore', this.highScore.toString());
    }
    
    loadThemePreference() {
        // Default to dark mode
        const savedTheme = localStorage.getItem('snakeTheme') || 'dark';
        this.setTheme(savedTheme);
    }
    
    setTheme(theme) {
        // Save preference
        localStorage.setItem('snakeTheme', theme);
        
        // Apply theme
        document.body.className = theme === 'dark' ? '' : 'light-theme';
        
        // Update UI buttons
        document.querySelectorAll('.theme-option').forEach(b => b.classList.remove('active'));
        const activeBtn = document.querySelector(`.theme-option[data-theme="${theme}"]`);
        if (activeBtn) {
            activeBtn.classList.add('active');
        }
        
        // Sync with Telegram if available
        if (window.Telegram?.WebApp) {
            const tg = window.Telegram.WebApp;
            if (theme === 'dark') {
                tg.setHeaderColor('#1a1a2e');
                tg.setBackgroundColor('#1a1a2e');
            } else {
                tg.setHeaderColor('#f0f0f5');
                tg.setBackgroundColor('#f0f0f5');
            }
        }
    }
    
    playEatSound() {
        if (!this.soundEnabled) return;
        
        try {
            if (!this.audioContext) {
                this.audioContext = new (window.AudioContext || window.webkitAudioContext)();
            }
            
            const oscillator = this.audioContext.createOscillator();
            const gainNode = this.audioContext.createGain();
            
            oscillator.connect(gainNode);
            gainNode.connect(this.audioContext.destination);
            
            oscillator.frequency.value = 1000;
            oscillator.type = 'square';
            gainNode.gain.setValueAtTime(this.volume * 0.25, this.audioContext.currentTime);
            gainNode.gain.exponentialRampToValueAtTime(0.01, this.audioContext.currentTime + 0.08);
            
            oscillator.start(this.audioContext.currentTime);
            oscillator.stop(this.audioContext.currentTime + 0.08);
        } catch (e) {
            console.log('Sound not available');
        }
    }
    
    playGameOverSound() {
        if (!this.soundEnabled) return;
        
        try {
            if (!this.audioContext) {
                this.audioContext = new (window.AudioContext || window.webkitAudioContext)();
            }
            
            const frequencies = [800, 600, 400];
            const duration = 0.4;
            const toneDuration = duration / frequencies.length;
            
            frequencies.forEach((freq, index) => {
                const oscillator = this.audioContext.createOscillator();
                const gainNode = this.audioContext.createGain();
                
                oscillator.connect(gainNode);
                gainNode.connect(this.audioContext.destination);
                
                oscillator.frequency.value = freq;
                oscillator.type = 'square';
                gainNode.gain.setValueAtTime(this.volume * 0.3, this.audioContext.currentTime + index * toneDuration);
                gainNode.gain.exponentialRampToValueAtTime(0.01, this.audioContext.currentTime + (index + 1) * toneDuration);
                
                oscillator.start(this.audioContext.currentTime + index * toneDuration);
                oscillator.stop(this.audioContext.currentTime + (index + 1) * toneDuration);
            });
        } catch (e) {
            console.log('Sound not available');
        }
    }
}

// Snake Class
class Snake {
    constructor(gridWidth, gridHeight) {
        const startX = Math.floor(gridWidth / 2);
        const startY = Math.floor(gridHeight / 2);
        
        this.body = [];
        for (let i = 0; i < 3; i++) {
            this.body.push({ x: startX - i, y: startY });
        }
        
        this.direction = DIRECTIONS.RIGHT;
        this.nextDirection = DIRECTIONS.RIGHT;
        this.growNext = false;
        this.animationTimer = 0;
    }
    
    changeDirection(newDirection) {
        // Prevent reversing into itself
        if (newDirection.x === -this.direction.x && newDirection.y === -this.direction.y) {
            return;
        }
        this.nextDirection = newDirection;
    }
    
    move() {
        this.direction = this.nextDirection;
        const head = this.body[0];
        const newHead = {
            x: head.x + this.direction.x,
            y: head.y + this.direction.y
        };
        
        this.body.unshift(newHead);
        
        if (!this.growNext) {
            this.body.pop();
        } else {
            this.growNext = false;
        }
        
        this.animationTimer++;
    }
    
    grow() {
        this.growNext = true;
    }
    
    checkCollision() {
        const head = this.body[0];
        
        // Wall collision
        if (head.x < 0 || head.x >= game.gridWidth || 
            head.y < 0 || head.y >= game.gridHeight) {
            return true;
        }
        
        // Self collision
        for (let i = 1; i < this.body.length; i++) {
            if (head.x === this.body[i].x && head.y === this.body[i].y) {
                return true;
            }
        }
        
        return false;
    }
    
    draw(ctx, gridSize) {
        this.body.forEach((segment, index) => {
            const x = segment.x * gridSize;
            const y = segment.y * gridSize;
            
            if (index === 0) {
                // Draw head
                this.drawHead(ctx, x, y, gridSize);
            } else {
                // Draw body segment
                const intensity = Math.max(100, 255 - (index * 15));
                ctx.fillStyle = `rgb(0, ${intensity}, 0)`;
                ctx.fillRect(x, y, gridSize, gridSize);
                ctx.strokeStyle = `rgb(0, ${Math.max(50, intensity - 100)}, 0)`;
                ctx.lineWidth = 2;
                ctx.strokeRect(x, y, gridSize, gridSize);
            }
        });
    }
    
    drawHead(ctx, x, y, gridSize) {
        const centerX = x + gridSize / 2;
        const centerY = y + gridSize / 2;
        const radius = gridSize / 2 - 2;
        
        // Head with pulse effect
        const pulse = Math.abs(Math.sin(this.animationTimer * 0.3)) * 80;
        ctx.fillStyle = `rgb(0, ${255 - pulse}, 0)`;
        ctx.beginPath();
        ctx.arc(centerX, centerY, radius, 0, Math.PI * 2);
        ctx.fill();
        
        ctx.strokeStyle = COLORS.DARK_GREEN;
        ctx.lineWidth = 2;
        ctx.stroke();
        
        // Eyes
        const eyeSize = 4;
        let eye1X, eye1Y, eye2X, eye2Y;
        
        if (this.direction === DIRECTIONS.RIGHT) {
            eye1X = centerX + 3; eye1Y = centerY - 3;
            eye2X = centerX + 3; eye2Y = centerY + 3;
        } else if (this.direction === DIRECTIONS.LEFT) {
            eye1X = centerX - 3; eye1Y = centerY - 3;
            eye2X = centerX - 3; eye2Y = centerY + 3;
        } else if (this.direction === DIRECTIONS.UP) {
            eye1X = centerX - 3; eye1Y = centerY - 3;
            eye2X = centerX + 3; eye2Y = centerY - 3;
        } else {
            eye1X = centerX - 3; eye1Y = centerY + 3;
            eye2X = centerX + 3; eye2Y = centerY + 3;
        }
        
        ctx.fillStyle = COLORS.WHITE;
        ctx.beginPath();
        ctx.arc(eye1X, eye1Y, eyeSize, 0, Math.PI * 2);
        ctx.arc(eye2X, eye2Y, eyeSize, 0, Math.PI * 2);
        ctx.fill();
        
        ctx.fillStyle = COLORS.BLACK;
        ctx.beginPath();
        ctx.arc(eye1X, eye1Y, eyeSize - 1, 0, Math.PI * 2);
        ctx.arc(eye2X, eye2Y, eyeSize - 1, 0, Math.PI * 2);
        ctx.fill();
    }
}

// Food Class
class Food {
    constructor(gridWidth, gridHeight) {
        this.gridWidth = gridWidth;
        this.gridHeight = gridHeight;
        this.position = { x: 0, y: 0 };
        this.animationTimer = 0;
        this.isSpecialFood = false;
    }
    
    spawn(snakeBody, foodCount) {
        this.foodCount = foodCount;
        this.isSpecialFood = (foodCount > 0 && foodCount % 5 === 0);
        
        // Use current grid dimensions (in case canvas was resized)
        const gridWidth = window.game ? window.game.gridWidth : this.gridWidth;
        const gridHeight = window.game ? window.game.gridHeight : this.gridHeight;
        
        // Update stored dimensions
        this.gridWidth = gridWidth;
        this.gridHeight = gridHeight;
        
        let attempts = 0;
        while (attempts < 100) {
            this.position = {
                x: Math.floor(Math.random() * gridWidth),
                y: Math.floor(Math.random() * gridHeight)
            };
            
            // Check if position is not on snake
            let valid = true;
            for (const segment of snakeBody) {
                if (segment.x === this.position.x && segment.y === this.position.y) {
                    valid = false;
                    break;
                }
            }
            
            if (valid) {
                this.animationTimer = 0;
                return;
            }
            attempts++;
        }
    }
    
    draw(ctx, gridSize) {
        this.animationTimer++;
        const pulse = Math.abs(Math.sin(this.animationTimer * 0.3)) * 50;
        
        const x = this.position.x * gridSize;
        const y = this.position.y * gridSize;
        const centerX = x + gridSize / 2;
        const centerY = y + gridSize / 2;
        const radius = gridSize / 2 - 2;
        
        // Glow effect
        const glowRadius = radius + pulse / 10;
        if (this.isSpecialFood) {
            ctx.fillStyle = 'rgba(255, 255, 255, 0.3)';
        } else {
            ctx.fillStyle = 'rgba(255, 0, 0, 0.2)';
        }
        ctx.beginPath();
        ctx.arc(centerX, centerY, glowRadius, 0, Math.PI * 2);
        ctx.fill();
        
        // Main food circle
        if (this.isSpecialFood) {
            ctx.fillStyle = COLORS.WHITE;
            ctx.strokeStyle = COLORS.YELLOW;
        } else {
            const redValue = 255 - Math.floor(pulse);
            ctx.fillStyle = `rgb(255, ${redValue}, ${redValue})`;
            ctx.strokeStyle = COLORS.WHITE;
        }
        
        ctx.beginPath();
        ctx.arc(centerX, centerY, radius, 0, Math.PI * 2);
        ctx.fill();
        ctx.lineWidth = 2;
        ctx.stroke();
        
        // Sparkle effect
        const sparkleAngle = this.animationTimer * 0.5;
        const sparkleRadius = radius + 3;
        const sparkleX = centerX + Math.cos(sparkleAngle) * sparkleRadius;
        const sparkleY = centerY + Math.sin(sparkleAngle) * sparkleRadius;
        
        ctx.fillStyle = COLORS.YELLOW;
        ctx.beginPath();
        ctx.arc(sparkleX, sparkleY, 2, 0, Math.PI * 2);
        ctx.fill();
        
        // Special food indicator
        if (this.isSpecialFood) {
            ctx.fillStyle = COLORS.BLACK;
            ctx.font = 'bold 20px Arial';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText('5', centerX, centerY);
            
            // Additional sparkles
            for (let i = 0; i < 3; i++) {
                const angle = sparkleAngle + (i * 2 * Math.PI / 3);
                const sx = centerX + Math.cos(angle) * (sparkleRadius + 5);
                const sy = centerY + Math.sin(angle) * (sparkleRadius + 5);
                ctx.beginPath();
                ctx.arc(sx, sy, 1, 0, Math.PI * 2);
                ctx.fill();
            }
        }
    }
}

// Initialize game
let game;
window.addEventListener('DOMContentLoaded', () => {
    game = new GameState();
    window.game = game; // Make globally accessible for Telegram integration
});

