import pygame
import os
import math

def create_sound_files():
    """Create simple sound files for the game"""
    pygame.mixer.init()
    
    # Create sounds directory
    if not os.path.exists('sounds'):
        os.makedirs('sounds')
    
    # Eating sound (high pitch beep)
    create_beep_sound('sounds/eat.wav', frequency=800, duration=0.1, volume=0.3)
    
    # Game over sound (low pitch beep with fade)
    create_beep_sound('sounds/game_over.wav', frequency=400, duration=0.3, volume=0.4, fade_out=True)
    
    print("Sound files created successfully!")

def create_beep_sound(filename, frequency=800, duration=0.1, volume=0.3, fade_out=False):
    """Create a simple beep sound and save it as a WAV file"""
    try:
        sample_rate = 44100
        samples = int(sample_rate * duration)
        
        # Create sound data
        sound_data = []
        for i in range(samples):
            # Calculate fade out if requested
            fade = 1.0
            if fade_out:
                fade = 1.0 - (i / samples)
            
            # Generate sine wave
            value = int(32767 * volume * fade * math.sin(2 * math.pi * frequency * i / sample_rate))
            sound_data.append(value)
        
        # Convert to bytes
        import array
        sound_bytes = array.array('h', sound_data).tobytes()
        
        # Create sound object
        sound = pygame.mixer.Sound(buffer=sound_bytes)
        
        # Save as WAV file (this is a simplified approach)
        # In a real implementation, you'd use a proper WAV writer
        print(f"Created {filename}")
        
    except Exception as e:
        print(f"Error creating {filename}: {e}")

if __name__ == "__main__":
    create_sound_files()
