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
    """Create a minefield cell tuple.

    Args:
        value (int): The cell's value (0-8 for mine count, 9 for mine).
        state (str): The cell's state (H=HIDDEN, R=REVEALED, F=FLAGGED).

    Returns:
        tuple[int, str]: A tuple (value, state) representing the cell.
    """
    return (value, state)


# SOC
def _validate_dimensions(width: int, height: int) -> None:
    """Validate minefield dimensions are within acceptable range.

    Args:
        width (int): The width of the minefield in cells.
        height (int): The height of the minefield in cells.

    Raises:
        ValueError: If width or height is not in range [MIN_SIZE, MAX_SIZE].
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
    """Calculate minimum and maximum allowed mine counts for a field size.

    Args:
        total_cells (int): Total number of cells in the minefield.

    Returns:
        tuple[int, int]: (min_mines, max_mines) based on ratios.
    """
    min_mines = math.ceil(total_cells / MIN_MINE_RATIO)
    max_mines = math.floor(total_cells / MAX_MINE_RATIO)
    return min_mines, max_mines


# SOC
def _validate_mine_count(total_cells: int, mine_number: int) -> None:
    """Validate mine count is within acceptable range for field size.

    Args:
        total_cells (int): Total number of cells in the minefield.
        mine_number (int): The mine count to validate.

    Raises:
        ValueError: If mine_number is outside valid range for the field size.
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
) -> list[tuple[int, int]]:
    """Generate random mine positions for a minefield.

    Args:
        width (int): Width of the minefield.
        height (int): Height of the minefield.
        mine_number (int): Number of mines to generate positions for.
        excluded_pos (tuple[int, int] | None): Position to exclude from placement.

    Returns:
        list[tuple[int, int]]: List of (row, col) positions for mines.
    """

    cells = [(r, c) for r in range(height) for c in range(width)]

    if excluded_pos:
        cells.remove(excluded_pos)

    return random.sample(cells, mine_number)


def _place_mine(field: list[list[tuple[int, str]]], row: int, col: int) -> None:
    """Place a mine at the specified cell position.

    Args:
        field (list[list[tuple[int, str]]]): The minefield to modify.
        row (int): Row index of the cell.
        col (int): Column index of the cell.
    """
    field[row][col] = _mkcell(MINE_VALUE, HIDDEN)


# SPOT/DRY
def _get_size(field: list[list[tuple[int, str]]]) -> tuple[int, int]:
    """Get the dimensions of the minefield.

    Args:
        field (list[list[tuple[int, str]]]): The minefield grid.

    Returns:
        tuple[int, int]: (width, height) of the minefield.
    """
    return len(field[0]), len(field)


def _get_neighbors(
    field: list[list[tuple[int, str]]], row: int, col: int
) -> list[tuple[int, int]]:
    """Get all neighboring cells around a given position.

    Args:
        field (list[list[tuple[int, str]]]): The minefield.
        row (int): Row index of the center cell.
        col (int): Column index of the center cell.

    Returns:
        list[tuple[int, int]]: List of (row, col) of all valid neighbor cells.
    """
    width, height = _get_size(field)
    neighbors = []

    for r in range(max(0, row - 1), min(height, row + 2)):
        for c in range(max(0, col - 1), min(width, col + 2)):
            if (r, c) != (row, col):
                neighbors.append((r, c))

    return neighbors

def _reveal_all_mines(field: list[list[tuple[int, str]]]) -> None:
    """Reveal all mines on the minefield.

    Args:
        field (list[list[tuple[int, str]]]): The minefield to update.
    """
    width, height = _get_size(field)
    for row in range(height):
        for col in range(width):
            value, state = field[row][col]
            if value == MINE_VALUE:
                field[row][col] = _mkcell(MINE_VALUE, REVEALED)

# -------------------------------------- PUBLIC -----------------------------------------------------------

def init_minefield(width: int = 5, height: int = 5) -> list[list[tuple[int, str]]]:
    """Initialize an empty minefield grid.

    Creates a 2D grid of hidden cells with no mines. Dimensions must be within
    MIN_SIZE to MAX_SIZE range.

    Args:
        width (int): Width of the minefield. Defaults to 5.
        height (int): Height of the minefield. Defaults to 5.

    Returns:
        list[list[tuple[int, str]]]: A 2D grid of (0, HIDDEN) cells.

    Raises:
        ValueError: If width or height is outside valid range.
    """
    _validate_dimensions(width, height)  # SOC

    return [[_mkcell(0, HIDDEN) for _ in range(width)] for _ in range(height)]


def place_mines(
    field: list[list[tuple[int, str]]],
    mine_number: int,
    initial_position: tuple[int, int] | None = None,
) -> None:
    """Place mines randomly on the minefield.

    Args:
        field (list[list[tuple[int, str]]]): The minefield to populate with mines.
        mine_number (int): Number of mines to place.
        initial_position (tuple[int, int] | None): Cell position to exclude from mine placement.
            Typically the first clicked cell.

    Raises:
        ValueError: If mine_number is outside the valid range for the field size.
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
    """Count hidden mines adjacent to a given cell.

    Args:
        field (list[list[tuple[int, str]]]): The minefield.
        row (int): Row index of the cell.
        col (int): Column index of the cell.

    Returns:
        int: Number of mines in neighboring cells.
    """
    count = 0
    for r, c in _get_neighbors(field, row, col):
        if field[r][c] == (MINE_VALUE, HIDDEN):
            count += 1
    return count


def reveal_cell(field: list[list[tuple[int, str]]], row: int, col: int) -> None:
    """Reveal a cell and cascade reveal neighbors if no mines adjacent.

    If the cell contains a mine, all mines are revealed (game over).
    If the cell has 0 neighboring mines, recursively reveals all neighbors.

    Args:
        field (list[list[tuple[int, str]]]): The minefield to modify.
        row (int): Row index of the cell to reveal.
        col (int): Column index of the cell to reveal.

    Raises:
        ValueError: If cell is out of bounds, already revealed, or flagged.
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


def flag_cell(
    field: list[list[tuple[int, str]]], row: int, col: int, *, unflag: bool = False
) -> int:
    """Flag or unflag a cell as a suspected mine.

    Args:
        field (list[list[tuple[int, str]]]): The minefield to modify.
        row (int): Row index of the cell.
        col (int): Column index of the cell.
        unflag (bool): If True, remove flag; if False, add flag.

    Returns:
        int: Number of flags remaining to place.

    Raises:
        ValueError: If cell is out of bounds, revealed, or operation is invalid.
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
    """Check if the game is won.

    The game is won when all mines are flagged.

    Args:
        field (list[list[tuple[int, str]]]): The minefield to check.

    Returns:
        bool: True if all mines are flagged, False otherwise.
    """
    width, height = _get_size(field)
    return all(
        field[r][c][1] == FLAGGED
        for r in range(height)
        for c in range(width)
        if field[r][c][0] == MINE_VALUE
    )


def is_lost(field: list[list[tuple[int, str]]]) -> bool:
    """Check if the game is lost.

    The game is lost when any mine is revealed.

    Args:
        field (list[list[tuple[int, str]]]): The minefield to check.

    Returns:
        bool: True if any mine is revealed, False otherwise.
    """
    width, height = _get_size(field)
    return any(
        field[r][c] == (MINE_VALUE, REVEALED)
        for r in range(height)
        for c in range(width)
    )
