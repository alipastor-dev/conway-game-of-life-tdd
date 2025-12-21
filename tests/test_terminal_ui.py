import pytest
from terminal_ui import Game
from board import Board




def test_render_output():
    game = Game()
    game.board = Board(3, 3)

    game.board.board[1][1] = 1

    result = game.get_board_string()

    # ASSERT: It should look like this
    # +---+
    # |   |
    # | # |
    # |   |
    # +---+

    expected_string = "+---+\n|   |\n| # |\n|   |\n+---+"
    
    assert result == expected_string