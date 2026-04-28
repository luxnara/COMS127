# Name: Yaren Congara
# Code Creation Date: April 2026
# Lab Number: [write your lab number here]
# Description: Refactored Pygame chimp game using an Entity parent class.

import os
import pygame


def load_sound(data_dir, name):
    """Load a sound file. If the sound cannot be loaded, return a silent object."""

    class NoneSound:
        def play(self):
            pass

    if not pygame.mixer.get_init():
        return NoneSound()

    fullname = os.path.join(data_dir, name)

    try:
        sound = pygame.mixer.Sound(fullname)
    except (pygame.error, FileNotFoundError):
        print("Cannot load sound:", name)
        sound = NoneSound()

    return sound


class Entity(pygame.sprite.Sprite):
    """Parent class for game objects that use an image and rect."""

    def __init__(self, data_dir, image_name, colorkey=None, scale=1):
        super().__init__()

        fullname = os.path.join(data_dir, image_name)

        image = pygame.image.load(fullname)
        image = image.convert()
        image = pygame.transform.scale_by(image, scale)

        if colorkey is not None:
            if colorkey == -1:
                colorkey = image.get_at((0, 0))
            image.set_colorkey(colorkey, pygame.RLEACCEL)

        self.image = image
        self.rect = image.get_rect()


class Fist(Entity):
    """Moves a clenched fist on the screen, following the mouse."""

    def __init__(self, data_dir, image_name, colorkey=None, scale=1):
        super().__init__(data_dir, image_name, colorkey, scale)
        self.fist_offset = (-235, -80)
        self.punching = False

    def update(self):
        """Move the fist based on the mouse position."""
        pos = pygame.mouse.get_pos()
        self.rect.topleft = pos
        self.rect.move_ip(self.fist_offset)

        if self.punching:
            self.rect.move_ip(15, 25)

    def punch(self, target):
        """Return True if the fist collides with the target."""
        if not self.punching:
            self.punching = True
            hitbox = self.rect.inflate(-5, -5)
            return hitbox.colliderect(target.rect)

        return False

    def unpunch(self):
        """Pull the fist back."""
        self.punching = False


class Chimp(Entity):
    """Moves a monkey across the screen and spins it when punched."""

    def __init__(self, data_dir, image_name, colorkey=None, scale=1):
        super().__init__(data_dir, image_name, colorkey, scale)

        screen = pygame.display.get_surface()
        self.area = screen.get_rect()
        self.rect.topleft = 10, 90
        self.move = 18
        self.dizzy = False

    def update(self):
        """Walk or spin depending on the chimp's state."""
        if self.dizzy:
            self._spin()
        else:
            self._walk()

    def _walk(self):
        """Move the chimp across the screen and turn at the edges."""
        newpos = self.rect.move((self.move, 0))

        if not self.area.contains(newpos):
            if self.rect.left < self.area.left or self.rect.right > self.area.right:
                self.move = -self.move
                newpos = self.rect.move((self.move, 0))
                self.image = pygame.transform.flip(self.image, True, False)

        self.rect = newpos

    def _spin(self):
        """Spin the chimp image."""
        center = self.rect.center
        self.dizzy = self.dizzy + 12

        if self.dizzy >= 360:
            self.dizzy = False
            self.image = self.original
        else:
            self.image = pygame.transform.rotate(self.original, self.dizzy)

        self.rect = self.image.get_rect(center=center)

    def punched(self):
        """Cause the chimp to start spinning."""
        if not self.dizzy:
            self.dizzy = True
            self.original = self.image


def main():
    """Initialize and run the chimp game."""

    # Initialize Everything
    pygame.init()
    screen = pygame.display.set_mode((1280, 480), pygame.SCALED)
    pygame.display.set_caption("Monkey Fever")
    pygame.mouse.set_visible(False)

    if not pygame.font:
        print("Warning, fonts disabled")
    if not pygame.mixer:
        print("Warning, sound disabled")

    main_dir = os.path.split(os.path.abspath(__file__))[0]
    data_dir = os.path.join(main_dir, "data")

    # Create The Background
    background = pygame.Surface(screen.get_size())
    background = background.convert()
    background.fill((170, 238, 187))

    # Put Text On The Background, Centered
    font = pygame.Font(None, 64)
    text = font.render("Pummel The Chimp, And Win $$$", True, (10, 10, 10))
    textpos = text.get_rect(centerx=background.get_width() / 2, y=10)
    background.blit(text, textpos)

    # Display The Background
    screen.blit(background, (0, 0))
    pygame.display.flip()

    # Prepare Game Objects
    whiff_sound = load_sound(data_dir, "whiff.wav")
    punch_sound = load_sound(data_dir, "punch.wav")

    chimp = Chimp(data_dir, "chimp.png", -1, 4)
    fist = Fist(data_dir, "fist.png", -1)

    all_sprites = pygame.sprite.Group(chimp, fist)
    clock = pygame.Clock()

    # Main Loop
    going = True

    while going:
        clock.tick(60)

        # Handle Input Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                going = False

            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                going = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if fist.punch(chimp):
                    punch_sound.play()
                    chimp.punched()
                else:
                    whiff_sound.play()

            elif event.type == pygame.MOUSEBUTTONUP:
                fist.unpunch()

        all_sprites.update()

        # Draw Everything
        screen.blit(background, (0, 0))
        all_sprites.draw(screen)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()