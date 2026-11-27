import pygame
from pathlib import Path


class AudioManager:

    def __init__(self):

        self.enabled = False
        self.sounds = {}
        self.current_music = None

        self.music_volume = 0.35
        self.sound_volume = 0.60

        self.audio_path = (
            Path(__file__).resolve().parent.parent
            / "assets" / "audio"
        )

        try:

            if not pygame.mixer.get_init():
                pygame.mixer.init()

            self.enabled = True

            self.load_sounds()

        except pygame.error as error:

            print("Audio initialization failed:", error)

    # Load sound effects
    def load_sounds(self):

        sound_names = [
            "attack",
            "damage",
            "potion",
            "level_up",
            "victory",
            "defeat",
            "click",
            "save"
        ]

        for name in sound_names:

            path = self.audio_path / f"{name}.wav"

            try:

                sound = pygame.mixer.Sound(str(path))

                sound.set_volume(self.sound_volume)

                self.sounds[name] = sound

            except (FileNotFoundError, pygame.error):

                print(f"Sound not found: {name}")

    # Play background music
    def play_music(self, name):

        if not self.enabled:
            return

        if self.current_music == name:
            return

        path = self.audio_path / f"{name}.ogg"

        try:

            pygame.mixer.music.load(str(path))

            pygame.mixer.music.set_volume(
                self.music_volume
            )

            pygame.mixer.music.play(-1, fade_ms=500)

            self.current_music = name

        except (FileNotFoundError, pygame.error):

            print(f"Music not found: {name}")

    # Play sound effect
    def play_sound(self, name):

        if not self.enabled:
            return

        if name in self.sounds:

            self.sounds[name].play()

    # Stop music
    def stop_music(self):

        if self.enabled:

            pygame.mixer.music.stop()

            self.current_music = None

    # Change music volume
    def set_music_volume(self, volume):

        self.music_volume = max(0, min(1, volume))

        if self.enabled:

            pygame.mixer.music.set_volume(
                self.music_volume
            )

    # Change sound effects volume
    def set_sound_volume(self, volume):

        self.sound_volume = max(0, min(1, volume))

        for sound in self.sounds.values():

            sound.set_volume(self.sound_volume)

    # Stop all audio
    def stop_all(self):

        if self.enabled:

            self.stop_music()

            pygame.mixer.stop()