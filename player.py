import pygame
from typing import Tuple


class Player:
    def __init__(self, x: int, y: int, tile_size: int):
        self.x = x
        self.y = y
        self.tile_size = tile_size
        self.image = pygame.Surface((tile_size, tile_size))
        self.image.fill((0, 128, 255))
        pygame.draw.circle(
            self.image,
            (255, 255, 255),
            (tile_size // 3, tile_size // 3),
            tile_size // 6,
        )

    def move(self, dx: int, dy: int, walls: set, boxes: list) -> bool:
        new_x = self.x + dx
        new_y = self.y + dy

        if (new_x, new_y) in walls:
            return False

        for box in boxes:
            if box.x == new_x and box.y == new_y:
                if not box.move(dx, walls, boxes):
                    return False

        self.x = new_x
        self.y = new_y
        return True

    def draw(self, screen: pygame.Surface):
        screen.blit(self.image, (self.x * self.tile_size, self.y * self.tile_size))

    def get_position(self) -> Tuple[int, int]:
        return (self.x, self.y)
