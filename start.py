from UI import UI
from game import SnakeGame
from terminal_ui import SnakeUi

game = SnakeGame(10 , 15)
#ui = SnakeUi(game)
ui = UI(game)
ui.run()