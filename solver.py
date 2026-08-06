import csv


def load_board(filename):
    board = []

    with open(filename, encoding="utf-8", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            # Pomijamy ewentualne puste wiersze.
            if not row:
                continue

            numbers = []

            for number in row:
                numbers.append(int(number.strip()))

            board.append(numbers)

    if len(board) != 9:
        raise ValueError("Plansza musi zawierać dokładnie 9 wierszy")

    for row in board:
        if len(row) != 9:
            raise ValueError("Każdy wiersz musi zawierać dokładnie 9 liczb")

        for number in row:
            if number < 0 or number > 9:
                raise ValueError("Dozwolone są tylko liczby od 0 do 9")

    return board


def used_row(board, row_index):
    used = set()

    for number in board[row_index]:
        if number != 0:
            used.add(number)

    return used


def used_column(board, column_index):
    used = set()

    for row in board:
        number = row[column_index]

        if number != 0:
            used.add(number)

    return used


def used_square(board, row_index, column_index):
    used = set()

    start_row = (row_index // 3) * 3
    start_column = (column_index // 3) * 3

    for row in range(start_row, start_row + 3):
        for column in range(start_column, start_column + 3):
            number = board[row][column]

            if number != 0:
                used.add(number)

    return used


def get_candidates(board, row_index, column_index):
    all_numbers = set(range(1, 10))

    candidates = (
        all_numbers
        - used_row(board, row_index)
        - used_column(board, column_index)
        - used_square(board, row_index, column_index)
    )

    return candidates


def find_best_cell(board):
    best_cell = None
    best_candidates = None

    for row in range(9):
        for column in range(9):
            # Interesują nas wyłącznie puste pola.
            if board[row][column] != 0:
                continue

            candidates = get_candidates(board, row, column)

            # To pole nie ma żadnej możliwej wartości.
            # Oznacza to sprzeczność w aktualnej gałęzi.
            if len(candidates) == 0:
                return row, column, candidates

            if (
                best_candidates is None
                or len(candidates) < len(best_candidates)
            ):
                best_cell = (row, column)
                best_candidates = candidates

                # Nie znajdziemy pola z mniejszą liczbą możliwości.
                if len(candidates) == 1:
                    return row, column, candidates

    # Brak pustych pól — plansza jest rozwiązana.
    if best_cell is None:
        return None

    row, column = best_cell
    return row, column, best_candidates


def solve(board):
    best_cell = find_best_cell(board)

    # Nie ma pustych pól.
    if best_cell is None:
        return True

    row, column, candidates = best_cell

    # Puste pole bez możliwej wartości oznacza,
    # że wcześniejszy wybór był błędny.
    if len(candidates) == 0:
        return False

    for number in sorted(candidates):
        # Próbujemy wpisać liczbę.
        board[row][column] = number

        # Rekurencyjnie rozwiązujemy pozostałą część.
        if solve(board):
            return True

        # Wybór się nie udał, więc cofamy zmianę.
        board[row][column] = 0

    return False


def has_duplicates(numbers):
    numbers_without_zeros = []

    for number in numbers:
        if number != 0:
            numbers_without_zeros.append(number)

    return len(numbers_without_zeros) != len(set(numbers_without_zeros))


def is_board_valid(board):
    # Sprawdzenie wierszy.
    for row in range(9):
        if has_duplicates(board[row]):
            return False

    # Sprawdzenie kolumn.
    for column in range(9):
        column_numbers = []

        for row in range(9):
            column_numbers.append(board[row][column])

        if has_duplicates(column_numbers):
            return False

    # Sprawdzenie kwadratów 3 × 3.
    for start_row in range(0, 9, 3):
        for start_column in range(0, 9, 3):
            square_numbers = []

            for row in range(start_row, start_row + 3):
                for column in range(start_column, start_column + 3):
                    square_numbers.append(board[row][column])

            if has_duplicates(square_numbers):
                return False

    return True


def print_board(board):
    for row in range(9):
        if row != 0 and row % 3 == 0:
            print("-" * 21)

        for column in range(9):
            if column != 0 and column % 3 == 0:
                print("|", end=" ")

            number = board[row][column]

            if number == 0:
                print(".", end=" ")
            else:
                print(number, end=" ")

        print()

def main():
    board = load_board("data/sudoku.csv")
    
    print("Plansza wejściowa:")
    print_board(board)
    
    if not is_board_valid(board):
        print("\nPlansza wejściowa jest niepoprawna.")
    elif solve(board):
        print("\nRozwiązanie:")
        print_board(board)
    else:
        print("\nTo Sudoku nie ma rozwiązania.")
if __name__ == "__main__":
    main()
