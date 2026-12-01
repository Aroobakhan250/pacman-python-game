import asyncio
import pygame
from pygame.locals import *
from constants import *

MAX_NAME_LEN = 12


async def ask_name(screen):
    """Game se pehle player ka naam poochti hay. Enter dabane par naam return karti hay."""
    clock = pygame.time.Clock()
    title_font = pygame.font.Font("PressStart2P-Regular.ttf", 20)
    font = pygame.font.Font("PressStart2P-Regular.ttf", 14)
    small = pygame.font.Font("PressStart2P-Regular.ttf", 10)
    name = ""
    blink = 0

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                raise SystemExit
            elif event.type == KEYDOWN:
                if event.key in (K_RETURN, K_KP_ENTER):
                    return name.strip() or "PLAYER"
                elif event.key == K_BACKSPACE:
                    name = name[:-1]
                elif event.unicode and event.unicode.isprintable() and len(name) < MAX_NAME_LEN:
                    name += event.unicode

        blink += clock.tick(30)
        cursor = "_" if (blink // 500) % 2 == 0 else " "

        screen.fill(BLACK)
        lines = [
            (title_font, "PAC-MAN", YELLOW, SCREENHEIGHT // 4),
            (font, "ENTER YOUR NAME", WHITE, SCREENHEIGHT // 2 - 30),
            (font, name + cursor, YELLOW, SCREENHEIGHT // 2 + 10),
            (small, "PRESS ENTER TO START", WHITE, SCREENHEIGHT // 2 + 90),
        ]
        for f, text, color, y in lines:
            surf = f.render(text, True, color)
            screen.blit(surf, surf.get_rect(center=(SCREENWIDTH // 2, y)))
        pygame.display.update()
        await asyncio.sleep(0)
