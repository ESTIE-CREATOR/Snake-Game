// Telegram Mini App Integration
let tg = window.Telegram?.WebApp;

if (tg) {
    tg.ready();
    tg.expand();
    
    // Set theme colors (dark mode default)
    tg.setHeaderColor('#1a1a2e');
    tg.setBackgroundColor('#1a1a2e');
    
    // Sync with Telegram theme (default to dark)
    const syncTelegramTheme = () => {
        const telegramTheme = tg.colorScheme || 'dark';
        if (telegramTheme === 'light') {
            document.body.className = 'light-theme';
            // Update theme button if exists
            const lightOption = document.querySelector('.theme-option[data-theme="light"]');
            const darkOption = document.querySelector('.theme-option[data-theme="dark"]');
            if (lightOption && darkOption) {
                darkOption.classList.remove('active');
                lightOption.classList.add('active');
            }
        } else {
            // Default to dark mode
            document.body.className = '';
            const lightOption = document.querySelector('.theme-option[data-theme="light"]');
            const darkOption = document.querySelector('.theme-option[data-theme="dark"]');
            if (lightOption && darkOption) {
                lightOption.classList.remove('active');
                darkOption.classList.add('active');
            }
        }
    };
    
    // Listen for theme changes
    tg.onEvent('themeChanged', syncTelegramTheme);
    
    // Apply theme on load
    syncTelegramTheme();
    
    // Enable closing confirmation
    tg.enableClosingConfirmation();
    
    // Handle back button - wait for game to be initialized
    const setupBackButton = () => {
        if (window.game) {
            tg.BackButton.onClick(() => {
                if (window.game && window.game.gameState === 'playing') {
                    window.game.togglePause();
                } else {
                    window.game?.showMenu();
                }
            });
            
            // Show back button when in game
            const originalStartGame = window.game.startGame.bind(window.game);
            window.game.startGame = function() {
                originalStartGame();
                tg.BackButton.show();
            };
            
            const originalShowMenu = window.game.showMenu.bind(window.game);
            window.game.showMenu = function() {
                originalShowMenu();
                tg.BackButton.hide();
            };
        } else {
            // Retry if game not ready yet
            setTimeout(setupBackButton, 100);
        }
    };
    
    // Wait for DOM and game to be ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', setupBackButton);
    } else {
        setTimeout(setupBackButton, 100);
    }
    
    // Send score to Telegram (for leaderboards)
    window.sendScoreToTelegram = function(score) {
        if (tg && tg.sendData) {
            tg.sendData(JSON.stringify({
                type: 'score',
                score: score,
                timestamp: Date.now()
            }));
        }
    };
    
    // Receive data from Telegram
    tg.onEvent('viewportChanged', () => {
        // Handle viewport changes
        if (window.game && window.game.canvas) {
            window.game.setupCanvas();
        }
    });
    
    // Initialize Telegram user data
    if (tg.initDataUnsafe?.user) {
        const user = tg.initDataUnsafe.user;
        console.log('Telegram User:', user);
        // You can use user data for personalization
    }
    
    // Haptic feedback for mobile
    window.hapticFeedback = function(type = 'impact') {
        if (tg && tg.HapticFeedback) {
            if (type === 'impact') {
                tg.HapticFeedback.impactOccurred('medium');
            } else if (type === 'notification') {
                tg.HapticFeedback.notificationOccurred('success');
            }
        }
    };
    
    // Add haptic feedback to game events
    const setupHapticFeedback = () => {
        if (window.game) {
            const originalPlayEatSound = window.game.playEatSound.bind(window.game);
            window.game.playEatSound = function() {
                originalPlayEatSound();
                hapticFeedback('impact');
            };
            
            const originalGameOver = window.game.gameOver.bind(window.game);
            window.game.gameOver = function() {
                originalGameOver();
                hapticFeedback('notification');
            };
        } else {
            setTimeout(setupHapticFeedback, 100);
        }
    };
    
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', setupHapticFeedback);
    } else {
        setTimeout(setupHapticFeedback, 100);
    }
}

// Fallback for non-Telegram environments
if (!tg) {
    console.log('Running outside Telegram - using standard web mode');
}

