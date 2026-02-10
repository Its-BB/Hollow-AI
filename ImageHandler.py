import pygame


class ImageHandler:
    def __init__(self):
        self.pics = {}

    def load_from_file(self, filename, id=None):
        if id is None:
            id = filename
        self.pics[id] = pygame.image.load(filename).convert()

    def load_from_surface(self, surface, id):
        self.pics[id] = surface.convert_alpha()

    def render(self, surface, id, position=None, clear=False, size=None):
        if clear:
            surface.fill((5, 2, 23))

        if position is None:
            picX = int(surface.get_width() / 2 - self.pics[id].get_width() / 2)
        else:
            picX, picY = position

        if size is None:
            surface.blit(self.pics[id], (picX, picY))
        else:
            surface.blit(pygame.transform.smoothscale(self.pics[id], size), (picX, picY))


pygame.init()
pygame.display.set_caption("HOLLOW")
screen = pygame.display.set_mode((1000, 600), pygame.RESIZABLE)
handler = ImageHandler()


def load_images():
    for i in range(1, 65):
        handler.load_from_file(f"./pyframesn/{i}.jpg", str(i))


load_images()


def display():
    clock = pygame.time.Clock()
    for i in range(1, 11):
        handler.render(screen, str(i), (240, -5), True, (550, 550))
        pygame.display.flip()
        clock.tick(30)


# Main loop
display()
