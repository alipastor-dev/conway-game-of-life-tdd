from random import random


class Board():
    """ Separate the game logic from the UI to keep the backend agnostic. 
    This allows for UI improvements (like adding a GUI later) without modifying
    the core logic. """

    def __init__(self, board_width: int, board_height: int) -> None:
        self.board_width = board_width
        self.board_height = board_height
        self.board = self.create_board()

    def create_board(self) -> list[list[int]]:
        complete_list = []
        for y in range(self.board_height):
            new_list = []
            for x in range(self.board_width):
                new_list.append(0)
            complete_list.append(new_list)

        return complete_list

    def count_live_neighbors(self, x: int, y: int) -> int:
        count = 0
        for x_offset in [-1, 0, 1]: 
            for y_offset in [-1, 0, 1]:
                """Iterating through offsets [-1, 0, 1] allows us to
                efficiently check all 8 neighboring directions around a cell"""

                if x_offset == 0 and y_offset == 0:
                    continue
                new_x = x + x_offset
                new_y = y + y_offset

                if (new_x >= 0 and new_x < self.board_width and
                        new_y >= 0 and new_y < self.board_height):

                    if self.board[new_y][new_x] == 1:
                        count += 1
        return count

    # Only use if we overwrite self.board to watch a random cell
    def initialize_randomly(self) -> list[list[int]]:

        new_board = self.create_board()

        for y in range(self.board_height):

            for x in range(self.board_width):

                probabilities = random()

                if probabilities >= 0.45:

                    new_board[y][x] = 1

                else:

                    new_board[y][x] = 0

        return new_board

    def next_generation(self) -> None:
        new_board = self.create_board()

        for y in range(self.board_height):

            for x in range(self.board_width):

                live_neighbors = self.count_live_neighbors(x, y)

                if self.board[y][x] == 1 and live_neighbors < 2:
                    new_board[y][x] = 0

                if self.board[y][x] == 1 and (live_neighbors == 2
                                              or live_neighbors == 3):

                    new_board[y][x] = 1

                if self.board[y][x] == 1 and live_neighbors > 3:
                    new_board[y][x] = 0

                if self.board[y][x] == 0 and live_neighbors == 3:
                    new_board[y][x] = 1
        self.board = new_board
