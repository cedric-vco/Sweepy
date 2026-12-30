def init_minefield(width: int = 5, height: int = 5) -> list[list[int]]:
    """Initializes a minefield with the specified width and height.

    Args:
        width (int): The width of the minefield. Defaults to 5.
        height (int): The height of the minefield. Defaults to 5.

    Returns:
        list: A 2D list representing the minefield, initialized with zeros.
    """
    # Après refactoring
    return [[0 for _ in range(width)] for _ in range(height)]
