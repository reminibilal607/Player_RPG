import pygame
from gui.audio_manager import AudioManager

pygame.init()

audio = AudioManager()

# Test all music
musics = ["menu", "forest", "combat", "boss"]

for music in musics:

    print("Testing music:", music)

    audio.play_music(music)

    pygame.time.wait(5000)

audio.stop_music()

# Test all sound effects
sounds = [
    "attack",
    "damage",
    "potion",
    "level_up",
    "victory",
    "defeat",
    "click",
    "save"
]

for sound in sounds:

    print("Testing sound:", sound)

    audio.play_sound(sound)

    pygame.time.wait(2000)

audio.stop_all()

pygame.quit()

print("Audio test completed!")