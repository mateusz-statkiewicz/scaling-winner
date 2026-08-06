# scaling-winner
Basic sudoku solver
The solver reads the board from a CSV file, validates the input and finds a solution using recursive backtracking.

Empty cells are represented by `0`.

## Algorithm

The solver uses backtracking combined with the **Minimum Remaining Values** heuristic.

At every recursive step, it:

1. Finds all empty cells.
2. Calculates valid numbers for each cell.
3. Chooses the cell with the smallest number of candidates.
4. Tries each candidate recursively.
5. Reverts the choice when it leads to a contradiction.

Choosing the most constrained cell first usually reduces the number of branches that must be explored.

## Complexity

Let `E` be the number of empty cells.

A loose upper bound for the worst-case time complexity is:

```text
O(9^E)
```

The algorithm is exponential because every empty cell may theoretically have several possible values.

In practice, it is much faster because Sudoku constraints eliminate most candidates and incorrect branches are stopped early.

For a standard 9×9 board, checking a row, column and 3×3 box examines a fixed number of cells, so candidate validation can be treated as:

```text
O(1)
```

The maximum recursion depth is equal to the number of empty cells, giving additional space complexity:

```text
O(E)
```

## Validation

The program checks:

- whether the board contains exactly 9 rows,
- whether every row contains exactly 9 values,
- whether all values are between 0 and 9,
- whether rows, columns and boxes contain duplicate non-zero values.

## Tests

Automated tests verify:

- candidate calculation,
- solving a valid puzzle,
- detection of invalid boards,
- handling of unsolvable puzzles,
- handling of an already solved board,
- rejection of incorrectly formatted input.
