from copy import deepcopy

import pytest

from solver import get_candidates, is_board_valid, load_board, solve


PUZZLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],

    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],

    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]


SOLUTION = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],

    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],

    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]


def test_candidates_for_empty_cell():
    candidates = get_candidates(PUZZLE, 0, 2)

    assert candidates == {1, 2, 4}


def test_solver_finds_correct_solution():
    board = deepcopy(PUZZLE)

    result = solve(board)

    assert result is True
    assert board == SOLUTION
    assert is_board_valid(board) is True


def test_invalid_board_is_detected():
    board = deepcopy(PUZZLE)

    # W pierwszym wierszu pojawią się dwie cyfry 5.
    board[0][2] = 5

    assert is_board_valid(board) is False


def test_valid_but_unsolvable_board():
    board = deepcopy(PUZZLE)

    # Wstawienie 1 nie tworzy od razu powtórzenia,
    # ale uniemożliwia rozwiązanie całego Sudoku.
    board[0][2] = 1

    assert is_board_valid(board) is True
    assert solve(board) is False


def test_solved_board_stays_unchanged():
    board = deepcopy(SOLUTION)

    result = solve(board)

    assert result is True
    assert board == SOLUTION


def test_load_board_rejects_wrong_size(tmp_path):
    incorrect_file = tmp_path / "incorrect.csv"
    incorrect_file.write_text(
        "1,2,3\n4,5,6\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        load_board(incorrect_file)
