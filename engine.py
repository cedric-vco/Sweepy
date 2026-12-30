def init_minefield(width: int = 5, height: int = 5) -> list[list[int]]:
    """Initializes a minefield with the specified width and height.

    Args:
        width (int): The width of the minefield. Defaults to 5.
        height (int): The height of the minefield. Defaults to 5.

    Returns:
        list: A 2D list representing the minefield, initialized with zeros.
    """
    # Après refactoring
    if not 5 <= width <= 20:
        raise ValueError(f"Width must be between 5 and 20, got {width}")
    if not 5 <= height <= 20:
        raise ValueError(f"Height must be between 5 and 20, got {height}")

    return [[0 for _ in range(width)] for _ in range(height)]


def __place_mine(field: list[list[int]], row: int, col: int):
    """Places a mine at the specified position in the minefield.

    Args:
        field (list[list[int]]): The minefield to modify.
        row (int): The row index where the mine should be placed.
        col (int): The column index where the mine should be placed.
    """
    field[row][col] = 9


def place_mines(
    field: list[list[int]],
    mine_number: int,
    initial_position: tuple[int, int] | None = None,
):
    """Places mines randomly on the minefield.

    Args:
        field (list[list[int]]): The minefield to modify.
        mine_number (int): The number of mines to place on the field.

    Raises:
        ValueError: If there are not enough cells to place the requested number of mines.
    """
    import random

    height = len(field)
    length = len(field[0])

    cells = [(r, c) for r in range(length) for c in range(height)]
    if initial_position is not None:
        cells.remove(initial_position)

    for r, c in random.sample(cells, mine_number):
        __place_mine(field, r, c)
