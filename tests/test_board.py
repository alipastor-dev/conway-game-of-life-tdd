import pytest
from board import Board


def test_board_dimesions():
    board = Board(10, 20)
    assert board.board_width == 10
    assert board.board_height == 20

    assert len(board.board[0]) == 10
    assert len(board.board) == 20


def test_neigbor_counting():
    board = Board(5, 5)

    board.board[0][1] = 1
    board.board[1][0] = 1
    board.board[1][1] = 1

    live_neighbor = board.count_live_neighbors(0, 0)
    expected_lives = 3

    assert live_neighbor == expected_lives


def test_blinker_pattern():
    board = Board(5, 5)

    board.board[2][1] = 1
    board.board[2][2] = 1
    board.board[2][3] = 1
    board.next_generation()

    # Check live cells
    assert board.board[1][2] == 1
    assert board.board[2][2] == 1
    assert board.board[3][2] == 1

    # check deadcells
    assert board.board[2][1] == 0
    assert board.board[2][3] == 0