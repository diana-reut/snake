from board import SnakeBoard


class SnakeGame:

    def __init__(self, n , nr_apples):
        self.__board = SnakeBoard(n, nr_apples)

    def change_direction(self, direction):
        self.__board.change_direction(direction)

    def move(self):
        self.__board.move()

    def right(self):
        self.__board.right()

    def left(self):
        self.__board.left()

    def up(self):
        self.__board.up()

    def down(self):
        self.__board.down()

    @property
    def board(self):
        return self.__board

    @property
    def n(self):
        return self.__board.n

    @property
    def nr_of_apples(self):
        return self.__board.nr_of_apples