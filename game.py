import pygame
from player import Player
from level import Level, LEVELS


class Game:
    def __init__(self):
        pygame.init()
        self.tile_size = 40
        self.width = 400
        self.height = 400
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Sokoban")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)

        self.current_level = 0
        self.move_count = 0
        self.level = None
        self.player = None
        self.load_level()

    def load_level(self):
        self.level = Level(LEVELS[self.current_level], self.tile_size)
        self.player = Player(
            self.level.player_start[0], self.level.player_start[1], self.tile_size
        )
        self.move_count = 0

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False

                dx, dy = 0, 0
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    dx = -1
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    dx = 1
                elif event.key in (pygame.K_UP, pygame.K_w):
                    dy = -1
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    dy = 1
                elif event.key == pygame.K_r:
                    self.load_level()
                    return True

                if dx != 0 or dy != 0:
                    boxes = [box.get_position() for box in self.level.boxes]
                    if self.player.move(dx, dy, self.level.walls, self.level.boxes):
                        self.move_count += 1

                        for box in self.level.boxes:
                            box.on_target = box.get_position() in self.level.targets

                        if self.level.check_win():
                            self.current_level += 1
                            if self.current_level >= len(LEVELS):
                                self.current_level = 0
                            self.load_level()
        return True

    def draw(self):
        self.screen.fill((200, 200, 200))

        self.level.draw(self.screen)

        for box in self.level.boxes:
            box.draw(self.screen)

        self.player.draw(self.screen)

        level_text = self.font.render(f"{self.level.name}", True, (0, 0, 0))
        moves_text = self.font.render(f"Moves: {self.move_count}", True, (0, 0, 0))

        self.screen.blit(level_text, (10, 10))
        self.screen.blit(moves_text, (10, 40))

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            running = self.handle_input()
            self.draw()
            self.clock.tick(30)

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()
