import os
import time
from board import Board


class Game():
    def __init__(self) -> None:
        self.board = Board(40, 35)

    def run(self):
        while True:
            self.render()
            self.update()

    def get_board_string(self) -> str:
        output = ""

        # Top border
        output += "+" + "-" * self.board.board_width + "+\n"

        # Middle
        for y in range(self.board.board_height):
            output += "|"
            for x in range(self.board.board_width):
                if self.board.board[y][x] == 1:
                    output += "#"
                else:
                    output += " "
            output += "|\n"

        output += "+" + "-" * self.board.board_width + "+"

        return output

    def render(self) -> None:

        # Use os.name to detect the operating system
        # (Windows vs. Unix) and clear the terminal accordingly, ensuring
        # cross-platform compatibility.

        os.system("cls" if os.name == "nt" else "clear")
        frame = self.get_board_string()
        print(frame)

    def update(self) -> None:
        self.board.next_generation()
        time.sleep(0.5)


if __name__ == "__main__":
    game = Game()
    game.board.board = game.board.initialize_randomly()
    game.run()
