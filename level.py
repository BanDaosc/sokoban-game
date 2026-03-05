import pygame
from typing import List, Tuple, Set


LEVELS = [
    {
        "name": "Level 1",
        "map": [
            "  ##### ",
            "###   # ",
            "# $ # ##",
            "# #  . #",
            "#    # #",
            "## #   #",
            " #######",
        ],
    },
    {
        "name": "Level 2",
        "map": [
            "  #####  ",
            "###   ###",
            "#     $ #",
            "# .  #  #",
            "### $   #",
            "  #   ###",
            "  #####  ",
        ],
    },
    {
        "name": "Level 3",
        "map": [
            "#######",
            "#     #",
            "# .$. #",
            "#  $  #",
            "# .$. #",
            "#  @  #",
            "#######",
        ],
    },
]


class Level:
    def __init__(self, level_data: dict, tile_size: int):
        self.name = level_data["name"]
        self.tile_size = tile_size
        self.walls: Set[Tuple[int, int]] = set()
        self.targets: Set[Tuple[int, int]] = set()
        self.boxes: List = []
        self.player_start: Tuple[int, int] = (0, 0)
        self.parse_map(level_data["map"])

    def parse_map(self, map_data: List[str]):
        for y, row in enumerate(map_data):
            for x, char in enumerate(row):
                if char == "#":
                    self.walls.add((x, y))
                elif char == "$":
                    from box import Box

                    self.boxes.append(Box(x, y, self.tile_size))
                elif char == ".":
                    self.targets.add((x, y))
                elif char == "@":
                    self.player_start = (x, y)
                elif char == "*":
                    from box import Box

                    self.boxes.append(Box(x, y, self.tile_size))
                    self.targets.add((x, y))
                elif char == "+":
                    self.player_start = (x, y)
                    self.targets.add((x, y))

    def check_win(self) -> bool:
        return all(box.get_position() in self.targets for box in self.boxes)

    def draw(self, screen: pygame.Surface):
        for wall in self.walls:
            pygame.draw.rect(
                screen,
                (64, 64, 64),
                (
                    wall[0] * self.tile_size,
                    wall[1] * self.tile_size,
                    self.tile_size,
                    self.tile_size,
                ),
            )
            pygame.draw.rect(
                screen,
                (32, 32, 32),
                (
                    wall[0] * self.tile_size,
                    wall[1] * self.tile_size,
                    self.tile_size,
                    self.tile_size,
                ),
                2,
            )

        for target in self.targets:
            center = (
                target[0] * self.tile_size + self.tile_size // 2,
                target[1] * self.tile_size + self.tile_size // 2,
            )
            pygame.draw.circle(screen, (200, 50, 50), center, self.tile_size // 4)

    def reset(self, level_data: dict):
        self.walls.clear()
        self.targets.clear()
        self.boxes.clear()
        self.parse_map(level_data["map"])
