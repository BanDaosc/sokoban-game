import pygame
from typing import Tuple


class Box:
    def __init__(self, x: int, y: int, tile_size: int):
        self.x = x
        self.y = y
        self.tile_size = tile_size
        self.on_target = False
        self.image = pygame.Surface((tile_size, tile_size))
        self.image.fill((139, 69, 19))
        pygame.draw.rect(
            self.image, (101, 67, 33), (4, 4, tile_size - 8, tile_size - 8), 2
        )

    def move(self, dx: int, dy: int, walls: set, boxes: list) -> bool:
        new_x = self.x + dx
        new_y = self.y + dy

        if (new_x, new_y) in walls:
            return False

        for box in boxes:
            if box != self and box.x == new_x and box.y == new_y:
                return False

        self.x = new_x
        self.y = new_y
        return True

    def draw(self, screen: pygame.Surface):
        color = (255, 215, 0) if self.on_target else (139, 69, 19)
        self.image.fill(color)
        pygame.draw.rect(
            self.image, (101, 67, 33), (4, 4, self.tile_size - 8, self.tile_size - 8), 2
        )
        screen.blit(self.image, (self.x * self.tile_size, self.y * self.tile_size))

    def get_position(self) -> Tuple[int, int]:
        return (self.x, self.y)
