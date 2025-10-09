import pygame

from board import BoardError
from game import SnakeGame


class UI:
    def __init__(self, game):
        pygame.init()
        #we will create a timer so that the snake will also move on its own
        self.__game = game
        self.__n = game.n
        self.__nr_apples = game.nr_of_apples
        self.cell_size = 50
        self.screen = pygame.display.set_mode((self.__n * self.cell_size, self.__n * self.cell_size))
        pygame.display.set_caption("Snake Game")
        self.font = pygame.font.SysFont(None, 70)
        self.timer_started = False
        self.running = True
        self.game_over = False
        self.colors = {
            "background": (0, 0, 0),
            "snake": (0, 255, 0),
            "head": (0, 100, 0),
            "apple": (255, 0, 0),
            "text": (255, 255, 255)
        }

    def draw_board(self):
        board = self.__game.board.get_board()
        for i in range(self.__n):
            for j in range(self.__n):
                if board[i][j] == "*":
                    pygame.draw.rect(self.screen, self.colors["head"], (j * self.cell_size, i * self.cell_size, self.cell_size, self.cell_size))
                elif board[i][j] == "+":
                    pygame.draw.rect(self.screen, self.colors["snake"], (j * self.cell_size, i * self.cell_size, self.cell_size, self.cell_size))
                elif board[i][j] == "a":
                    pygame.draw.rect(self.screen, self.colors["apple"], (j * self.cell_size, i * self.cell_size, self.cell_size, self.cell_size))
                else:
                    pygame.draw.rect(self.screen, self.colors["background"],(j * self.cell_size, i * self.cell_size, self.cell_size, self.cell_size))
        pygame.display.flip()

    def draw_game_over(self):
        text = self.font.render("Game Over!", True, self.colors["text"])
        self.screen.blit(text, (self.screen.get_width() // 2 - text.get_width() // 2, self.screen.get_height() // 2 - text.get_height() // 2))
        pygame.display.flip()
        pygame.time.delay(2000)
        self.running = False

    def handle_keydown(self, event):
        if event.key == pygame.K_UP:
            self.__game.change_direction("up")
        elif event.key == pygame.K_DOWN:
            self.__game.change_direction("down")
        elif event.key == pygame.K_LEFT:
            self.__game.change_direction("left")
        elif event.key == pygame.K_RIGHT:
            self.__game.change_direction("right")
        if not self.timer_started:
            self.timer_started = True
            pygame.time.set_timer(pygame.USEREVENT, 300)

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN and not self.game_over:
                    try:
                        self.handle_keydown(event)
                    except BoardError as be:
                        self.game_over = True
                        pygame.display.set_caption("Game Over!")
                        self.draw_game_over()
                    except Exception as e:
                        print(e)
                elif event.type == pygame.USEREVENT:
                    try:
                        self.__game.move()
                    except BoardError as be:
                        self.game_over = True
                        pygame.display.set_caption("Game Over!")
                        self.draw_game_over()
            self.draw_board()
        pygame.quit()