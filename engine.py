import math
import random

MINE_VALUE = 9
MIN_SIZE = 5
MAX_SIZE = 20
MIN_MINE_RATIO = 5
MAX_MINE_RATIO = 3
REVEALED = "R"
FLAGGED = "F"
HIDDEN = "H"

## ------------------------------------- HELPERS ----------------------------------------------------------

# SPOT
def _mkcell(value: int, state: str) -> tuple[int, str]:
    """Returns a tuple of (value, state) representing a minefield cell.

    Args:
        value (int): The numerical value associated with the cell.
        state (str): The state string indicating the condition of the cell.

    Returns:
        tuple[int, str]: A tuple containing the cell's value and state.
    """
    return (value, state)


# SOC
def _validate_dimensions(width: int, height: int):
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
def _calculate_mine_limits(total_cells: int) -> tuple[int, int]:
    """Calculates the minimum and maximum number of mines based on the total number of cells.

    Args:
        total_cells (int): The total number of cells in the minefield.

    Returns:
        tuple[int, int]: A tuple containing the minimum and maximum number of mines.
    """

    min_mines = math.ceil(total_cells / MIN_MINE_RATIO)
    max_mines = math.floor(total_cells / MAX_MINE_RATIO)
    return min_mines, max_mines


# SOC
def _validate_mine_count(total_cells: int, mine_number: int):
    """Validates the number of mines to be placed on the minefield.

    Checks if the given mine number is within the calculated range of minimum and maximum mines.

    Args:
        total_cells (int): The total number of cells in the minefield.
        mine_number (int): The number of mines to be placed on the minefield.

    Raises:
        ValueError: If mine_number is not within the calculated range of minimum and maximum mines.
    """
    min_mines, max_mines = _calculate_mine_limits(total_cells)
    if not min_mines <= mine_number <= max_mines:
        raise ValueError(
            f"Mine count must be between {min_mines} and {max_mines}, got {mine_number}"
        )


# SOC
def _generate_mine_positions(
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

    cells = [(r, c) for r in range(height) for c in range(width)]

    if excluded_pos:
        cells.remove(excluded_pos)

    return random.sample(cells, mine_number)


def _place_mine(field: list[list[tuple[int, str]]], row: int, col: int):
    """Places a mine at the specified position in the minefield.

    Args:
        field (list[list[tuple[int, str]]]): The minefield to modify.
        row (int): The row index where the mine should be placed.
        col (int): The column index where the mine should be placed.
    """
    field[row][col] = _mkcell(MINE_VALUE, HIDDEN)


# SPOT/DRY
def _get_size(field: list[list[tuple[int, str]]]) -> tuple[int, int]:
    """Calculates and returns the width and height of the minefield.

    Args:
        field (list[list[tuple[int, str]]]): The 2D list representing the minefield.

    Returns:
        tuple[int, int]: A tuple containing the calculated width and height.
    """
    return len(field[0]), len(field)


def _get_neighbors(
    field: list[list[tuple[int, str]]], row: int, col: int
) -> list[tuple[int, int]]:
    """Returns the coordinates of all neighboring cells.

    Args:
        field (list[list[tuple[int, str]]]): The minefield.
        row (int): The row index of the cell.
        col (int): The column index of the cell.

    Returns:
        list[tuple[int, int]]: List of (row, col) coordinates of valid neighbors.
    """
    width, height = _get_size(field)
    neighbors = []

    for r in range(max(0, row - 1), min(height, row + 2)):
        for c in range(max(0, col - 1), min(width, col + 2)):
            if (r, c) != (row, col):
                neighbors.append((r, c))

    return neighbors

def _reveal_all_mines(field: list[list[tuple[int, str]]]):
    """Reveals all mines on the minefield by updating their state to 'R' (revealed)

    Args:
        field (list[list[tuple[int, str]]]):  The minefield
    """
    width, height = _get_size(field)
    for row in range(height):
        for col in range(width):
            value, state = field[row][col]
            if value == MINE_VALUE:
                field[row][col] = _mkcell(MINE_VALUE, REVEALED)

# -------------------------------------- PUBLIC -----------------------------------------------------------

def init_minefield(width: int = 5, height: int = 5) -> list[list[tuple[int, str]]]:
    """Initializes a minefield with the specified width and height.

    Args:
        width (int): The width of the minefield. Defaults to 5.
        height (int): The height of the minefield. Defaults to 5.

    Returns:
        list: A 2D list representing the minefield, initialized with zeros.
    """
    _validate_dimensions(width, height)  # SOC

    return [[_mkcell(0, HIDDEN) for _ in range(width)] for _ in range(height)]


def place_mines(
    field: list[list[tuple[int, str]]],
    mine_number: int,
    initial_position: tuple[int, int] | None = None,
):
    """Places mines on the minefield at specified positions.

    Args:
        field (list[list[tuple[int, str]]]): The minefield to modify.
        mine_number (int): The number of mines to place on the minefield.
        initial_position (tuple[int, int] | None, optional): A position to exclude from mine placement. Defaults to None.

    Raises:
        ValueError: If mine_number is not within the calculated range of minimum and maximum mines.
    """

    width, height = _get_size(field)

    num_cells = width * height

    _validate_mine_count(num_cells, mine_number)

    positions = _generate_mine_positions(width, height, mine_number, initial_position)

    for r, c in positions:
        _place_mine(field, r, c)


def count_neighboring_mines(
    field: list[list[tuple[int, str]]], row: int, col: int
) -> int:
    """Counts the number of neighboring mines around the specified cell.

    Args:
        field (list[list[tuple[int, str]]]): The minefield to search within.
        row (int): The row index of the cell to check neighbors for.
        col (int): The column index of the cell to check neighbors for.

    Returns:
        int: The count of neighboring mines around the specified cell.
    """
    count = 0
    for r, c in _get_neighbors(field, row, col):
        if field[r][c] == (MINE_VALUE, HIDDEN):
            count += 1
    return count


def reveal_cell(field: list[list[tuple[int, str]]], row: int, col: int):
    """Reveals the specified cell in the minefield.

    Updates the state of the cell to 'R' (revealed). If the cell contains a mine,
    its value remains as the mine count indicator (MINE_VALUE). Otherwise, it stores
    the number of neighboring mines. If a cell has 0 neighboring mines, recursively
    reveals all neighboring cells (cascade).

    Args:
        field (list[list[tuple[int, str]]]): The minefield to modify.
        row (int): The row index of the cell to reveal.
        col (int): The column index of the cell to reveal.
    """
    width, height = _get_size(field)

    if not (0 <= row < height and 0 <= col < width):
        raise ValueError(f"Cell at ({row}, {col}) is out of bounds.")

    value, state = field[row][col]
    if state == REVEALED:
        raise ValueError(
            f"Cell at ({row}, {col}) is already revealed. Cannot reveal it again."
        )
    elif state == FLAGGED:
        raise ValueError(f"Cannot reveal a cell that is flagged.")
    if value == MINE_VALUE:
        field[row][col] = _mkcell(MINE_VALUE, REVEALED)
        _reveal_all_mines(field)
    else:
        count = count_neighboring_mines(field, row, col)
        field[row][col] = _mkcell(count, REVEALED)

        if count == 0:
            for r, c in _get_neighbors(field, row, col):
                n_val, n_state = field[r][c]
                if n_state == HIDDEN and n_val != MINE_VALUE:
                    reveal_cell(field, r, c)
    if value == MINE_VALUE:
        field[row][col] = _mkcell(MINE_VALUE, REVEALED)
        _reveal_all_mines(field)
    else:
        count = count_neighboring_mines(field, row, col)
        field[row][col] = _mkcell(count, REVEALED)

        if count == 0:
            for r, c in _get_neighbors(field, row, col):
                n_val, n_state = field[r][c]
                if n_state == HIDDEN and n_val != MINE_VALUE:
                    reveal_cell(field, r, c)


def flag_cell(
    field: list[list[tuple[int, str]]], row: int, col: int, *, unflag: bool = False
) -> int:
    """Flags a cell in the minefield.

    Updates the state of the specified cell to 'FLAGGED' (F). If the cell already contains a flag, attempting to flag it again will not change its state. Note that this function does not raise an error for flags placed on mines or revealed cells; it simply sets the state to FLAGGED if the current state is not already FLAGGED.

    Args:
        field (list[list[tuple[int, str]]]): The minefield to modify.
        row (int): The row index of the cell to flag.
        col (int): The column index of the cell to flag.
        unflag (bool): If True, unflag the cell

    Returns:
        int: number of flags remaining

    """
    width, height = _get_size(field)
    if not (0 <= row < height and 0 <= col < width):
        raise ValueError(f"Cell at ({row}, {col}) is out of bounds.")

    value, state = field[row][col]

    if state == REVEALED:
        raise ValueError(f"Cell at ({row}, {col}) is either already revealed.")

    if unflag and state != FLAGGED:
        raise ValueError(f"You cannot unflag a cell that is not flagged.")

    field[row][col] = _mkcell(value, HIDDEN if unflag else FLAGGED)

    total = sum(
        1 for r in range(height) for c in range(width) if field[r][c][0] == MINE_VALUE
    )
    flagged = sum(
        1 for r in range(height) for c in range(width) if field[r][c][1] == FLAGGED
    )
    remaining = total - flagged

    if not 0 <= remaining <= total:
        raise ValueError(f"Invalid remaining flags count: {remaining}")

    return remaining


def is_won(field: list[list[tuple[int, str]]]) -> bool:
    """ """
    width, height = _get_size(field)
    return all(
        field[r][c][1] == FLAGGED
        for r in range(height)
        for c in range(width)
        if field[r][c][0] == MINE_VALUE
    )


def is_lost(field: list[list[tuple[int, str]]]) -> bool:
    """ """
    width, height = _get_size(field)
    return any(
        field[r][c] == (MINE_VALUE, REVEALED)
        for r in range(height)
        for c in range(width)
    )
