MINE_VALUE = 9
MIN_SIZE = 5
MAX_SIZE = 20
MIN_MINE_RATIO = 5
MAX_MINE_RATIO = 3


# SOC
def __validate_dimensions(width: int, height: int):
    """Validates the dimensions of the minefield.

    Checks if the given width and height are within the allowed range (MIN_SIZE to MAX_SIZE).

    Args:
        width (int): The width of the minefield.
        height (int): The height of the minefield.

    Raises:
        ValueError: If width or height is not within the allowed range.
    """
    if not MIN_SIZE <= width <= MAX_SIZE:
        raise ValueError(
            f"Width must be between {MIN_SIZE} and {MAX_SIZE}, got {width}"
        )
    if not MIN_SIZE <= height <= MAX_SIZE:
        raise ValueError(
            f"Height must be between {MIN_SIZE} and {MAX_SIZE}, got {height}"
        )


# SOC
def __calculate_mine_limits(total_cells: int) -> tuple[int, int]:
    """Calculates the minimum and maximum number of mines based on the total number of cells.

    Args:
        total_cells (int): The total number of cells in the minefield.

    Returns:
        tuple[int, int]: A tuple containing the minimum and maximum number of mines.
    """
    import math

    min_mines = math.ceil(total_cells / MIN_MINE_RATIO)
    max_mines = math.floor(total_cells / MAX_MINE_RATIO)
    return min_mines, max_mines


# SOC
def __validate_mine_count(total_cells: int, mine_number: int):
    """Validates the number of mines to be placed on the minefield.

    Checks if the given mine number is within the calculated range of minimum and maximum mines.

    Args:
        total_cells (int): The total number of cells in the minefield.
        mine_number (int): The number of mines to be placed on the minefield.

    Raises:
        ValueError: If mine_number is not within the calculated range of minimum and maximum mines.
    """
    min_mines, max_mines = __calculate_mine_limits(total_cells)
    if not min_mines <= mine_number <= max_mines:
        raise ValueError(
            f"Mine count must be between {min_mines} and {max_mines}, got {mine_number}"
        )


# SOC
def __generate_mine_positions(
    width: int,
    height: int,
    mine_number: int,
    excluded_pos: tuple[int, int] | None = None,
):
    """Generates mine positions on the minefield.

    Args:
        width (int): The width of the minefield.
        height (int): The height of the minefield.
        mine_number (int): The number of mines to generate positions for.
        excluded_pos (tuple[int, int] | None, optional): A position to exclude from mine placement. Defaults to None.

    Returns:
        list[tuple[int, int]]: A list of tuples representing the positions of the mines.
    """
    import random

    cells = [(r, c) for r in range(height) for c in range(width)]

    if excluded_pos:
        cells.remove(excluded_pos)

    return random.sample(cells, mine_number)


def __place_mine(field: list[list[int]], row: int, col: int):
    """Places a mine at the specified position in the minefield.

    Args:
        field (list[list[int]]): The minefield to modify.
        row (int): The row index where the mine should be placed.
        col (int): The column index where the mine should be placed.
    """
    field[row][col] = MINE_VALUE


def init_minefield(width: int = 5, height: int = 5) -> list[list[int]]:
    """Initializes a minefield with the specified width and height.

    Args:
        width (int): The width of the minefield. Defaults to 5.
        height (int): The height of the minefield. Defaults to 5.

    Returns:
        list: A 2D list representing the minefield, initialized with zeros.
    """
    __validate_dimensions(width, height)  # SOC

    return [[0 for _ in range(width)] for _ in range(height)]


def place_mines(
    field: list[list[int]],
    mine_number: int,
    initial_position: tuple[int, int] | None = None,
):
    """Places mines on the minefield at specified positions.

    Args:
        field (list[list[int]]): The minefield to modify.
        mine_number (int): The number of mines to place on the minefield.
        initial_position (tuple[int, int] | None, optional): A position to exclude from mine placement. Defaults to None.

    Raises:
        ValueError: If mine_number is not within the calculated range of minimum and maximum mines.
    """

    height = len(field)
    width = len(field[0])

    num_cells = width * height

    __validate_mine_count(num_cells, mine_number)

    positions = __generate_mine_positions(width, height, mine_number, initial_position)

    for r, c in positions:
        __place_mine(field, r, c)


def count_neighboring_mines(field: list[list[int]], row: int, col: int) -> int:
    height = len(field)
    width = len(field[0])
    count = 0

    for r in range(max(0, row - 1), min(height, row + 2)):
        for c in range(max(0, col - 1), min(width, col + 2)):
            if (r, c) != (row, col) and field[r][c] == 9:
                count += 1

    return count
