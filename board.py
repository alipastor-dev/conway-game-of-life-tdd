from random import random


class Board():
    def __init__(self, board_width: int, board_height: int):
        self.board_width = board_width
        self.board_height = board_height
        self.board = self.create_board()

    def create_board(self):
        complete_list = []
        for y in range(self.board_height):
            new_list = []
            for x in range(self.board_width):
                new_list.append(0)
            complete_list.append(new_list)

        return complete_list

    def count_live_neighbors(self, x: int, y: int):
        count = 0
        for x_offset in [-1, 0, 1]: 
            for y_offset in [-1, 0, 1]:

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
    def initialize_randomly(self):

        new_board = self.create_board()

        for y in range(self.board_height):

            for x in range(self.board_width):

                posibilities = random()

                if posibilities >= 0.45:

                    new_board[y][x] = 1

                else:

                    new_board[y][x] = 0

        return new_board

    def next_generation(self):
        new_board = self.create_board()

        for y in range(self.board_height):

            for x in range(self.board_width):

                current_live_neigbors = self.count_live_neighbors(x, y)

                if self.board[y][x] == 1 and current_live_neigbors < 2:
                    new_board[y][x] = 0

                if self.board[y][x] == 1 and (current_live_neigbors == 2
                                              or current_live_neigbors == 3):

                    new_board[y][x] = 1

                if self.board[y][x] == 1 and current_live_neigbors > 3:
                    new_board[y][x] = 0

                if self.board[y][x] == 0 and current_live_neigbors == 3:
                    new_board[y][x] = 1
        self.board = new_board
