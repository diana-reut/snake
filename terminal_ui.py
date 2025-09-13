from board import BoardError


class SnakeUi:

    def __init__(self, game):
        self.__game = game

    def move(self):
        self.__game.move()

    def move_number(self, number):
        for i in range(number):
            self.move()

    def right(self):
        self.__game.right()

    def left(self):
        self.__game.left()

    def up(self):
        self.__game.up()

    def down(self):
        self.__game.down()

    def run(self):
        options = {
            "move" : self.move,
            "right" : self.right,
            "left" : self.left,
            "up" : self.up,
            "down" : self.down
        }
        while True:
            try:
                print(self.__game.board)
                option = input()
                option = option.strip()
                option = option.lower()
                tokens = option.split(" ")
                if tokens[0] in options and len(tokens) == 1:
                    options[tokens[0]]()
                if len(tokens) == 2:
                    tokens[1] = int(tokens[1])
                    self.move_number(tokens[1])
            except ValueError as ve:
                print(ve)
            except BoardError as be:
                print(be)
                break