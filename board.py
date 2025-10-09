from texttable import Texttable
from random import randint

class BoardError(Exception):
    pass

class SnakeBoard:

    def __init__(self, n, nr_apples):
        """
        we will create the board with n rows and n columns as a matrix (vector of vectors)

        :param n: the number of rows and columns
        :param nr_apples: the number of apples you can find on the board at any given time
        """
        self.__n = n
        self.__nr_of_apples = nr_apples
        self.__board = []
        self.__snake = []
        self.__direction = "up" #the initial direction of the snake will be up

        for i in range (self.__n):
            aux = []
            for j in range (self.__n):
                aux.append(" ")
            self.__board.append(aux)

        #here we position the snake in the middle of the board
        self.__board[self.__n // 2 - 1][self.__n //2] = "*"
        self.__snake.append((self.__n // 2 - 1, self.__n //2))
        self.__board[self.__n // 2][self.__n //2] = "+"
        self.__snake.append((self.__n // 2, self.__n // 2))
        self.__board[self.__n // 2 + 1][self.__n //2] = "+"
        self.__snake.append((self.__n // 2 + 1, self.__n // 2))

        #now we place the apples
        apples = 0
        while apples < self.__nr_of_apples:
            self.place_apple()
            apples += 1

    def place_apple(self):
        """
        we place a new apple on the board
        :return: nothing
        """
        i = randint(0, self.__n - 1)
        j = randint(0, self.__n - 1)
        while self.__board[i][j] != " ":
            if j < self.__n - 1:
                j += 1
            elif i < self.__n - 1:
                i += 1
                j = 0
            else:
                i = 0
                j = 0
        self.__board[i][j] = "a"

    def __str__(self):
        """
        this function will return a string representation of the board using a texttable
        :return: the board as a texttable string
        """
        table = Texttable()
        for i in range(self.__n):
            table.add_row(self.__board[i])
        return table.draw()

    def move(self):
        if self.__direction == "up":
            self.up()
        elif self.__direction == "down":
            self.down()
        elif self.__direction == "left":
            self.left()
        elif self.__direction == "right":
            self.right()

    def up(self):
        (i, j) = self.__snake[0]
        if i == 0:
            raise BoardError("You hit the wall!")
        if self.__board[i - 1][j] == "+":
            raise BoardError("You lost!")
        if self.__board[i - 1][j] != "a":
            (ii, jj) = self.__snake.pop()
            self.__board[ii][jj] = " "
        else:
            self.__board[i - 1][j] = "+"
            self.place_apple()
        self.__snake.insert(0, (i - 1, j))
        self.__board[i - 1][j] = "*"
        self.__board[i][j] = "+"
        self.__direction = "up"


    def down(self):
        (i, j) = self.__snake[0]
        if i == self.__n - 1:
            raise BoardError("You hit the wall!")
        if self.__board[i + 1][j] == "+":
            raise BoardError("You lost!")
        if self.__board[i + 1][j] != "a":
            (ii, jj) = self.__snake.pop()
            self.__board[ii][jj] = " "
        else:
            self.__board[i + 1][j] = "+"
            self.place_apple()
        self.__snake.insert(0, (i+1,j))
        self.__board[i + 1][j] = "*"
        self.__board[i][j] = "+"
        self.__direction = "down"

    def left(self):
        (i, j) = self.__snake[0]
        if j == 0:
            raise BoardError("You hit the wall!")
        if self.__board[i][j - 1] == "+":
            raise BoardError("You lost!")
        if self.__board[i][j - 1] != "a":
            (ii, jj) = self.__snake.pop()
            self.__board[ii][jj] = " "
        else:
            self.__board[i][j - 1] = "+"
            self.place_apple()
        self.__snake.insert(0, (i, j-1))
        self.__board[i][j - 1] = "*"
        self.__board[i][j] = "+"
        self.__direction = "left"

    def right(self):
        (i, j) = self.__snake[0]
        if j == self.__n - 1:
            raise BoardError("You hit the wall!")
        if self.__board[i][j + 1] == "+":
            raise BoardError("You lost!")
        if self.__board[i][j + 1] != "a":
            (ii, jj) = self.__snake.pop()
            self.__board[ii][jj] = " "
        else:
            self.__board[i][j + 1] = "+"
            self.place_apple()
        self.__snake.insert(0, (i, j + 1))
        self.__board[i][j + 1] = "*"
        self.__board[i][j] = "+"
        self.__direction = "right"

    def get_board(self):
        return self.__board

    def change_direction(self, direction):
        self.__direction = direction

    @property
    def n(self):
        return self.__n

    @property
    def nr_of_apples(self):
        return self.__nr_of_apples

if __name__ == "__main__":
    board = SnakeBoard(7, 10)
    print(board, "\n")
    board.up()
    print(board, "\n")
    board.left()
    print(board, "\n")
    board.move()
    print(board, "\n")
    board.down()
    print(board, "\n")
    board.move()
    print(board, "\n")
    board.move()
    print(board, "\n")