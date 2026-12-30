import pytest

import engine
from engine import MINE_VALUE


@pytest.fixture
def empty_field() -> list[list[int]]:
    return engine.init_minefield(5, 10)


def test_init_minefield_square():
    assert engine.init_minefield() == [
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
    ]


def test_init_minefield_rect_field():
    assert engine.init_minefield(6, 5) == [
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
    ]


@pytest.mark.parametrize("width,height", [(5, 5), (5, 20), (20, 5), (20, 20)])
def test_init_minefield_boundaries(width: int, height: int):
    field = engine.init_minefield(width, height)
    assert len(field) == height, "Height boundary mismatch"
    assert len(field[0]) == width, "Width boundary mismatch"
    assert all(cell == 0 for line in field for cell in line), "Wrong initialization"


@pytest.mark.parametrize("width,height", [(1, 1), (21, 21), (2, 30), (30, 2)])
def test_reject_invalid_dimensions(width: int, height: int):
    with pytest.raises(ValueError):
        engine.init_minefield(width, height)


@pytest.mark.parametrize(
    "row,col", [(2, 2), (3, 0), (0, 3), (0, 0), (4, 4), (0, 4), (4, 0)]
)
def test_place_one_mine_on_field(empty_field: list[list[int]], row: int, col: int):
    engine.__place_mine(empty_field, row, col)
    assert empty_field[row][col] == 9


def test_place_ten_mines_on_field(empty_field: list[list[int]]):
    mines = 10
    engine.place_mines(empty_field, mines)
    assert sum(1 for row in empty_field for cell in row if cell == 9) == mines


def test_place_mines_randomly_on_minefield():
    pos_list = []
    for _ in range(5):
        field = engine.init_minefield(5, 5)  # déjà testé
        engine.place_mines(field, 5)
        pos = {(r, c) for r in range(5) for c in range(5) if field[r][c] == 9}
        pos_list.append(pos)

    assert any(pos_list[i] != pos_list[i + 1] for i in range(len(pos_list) - 1))


@pytest.mark.parametrize(
    "initial_pos", [(0, 0), (1, 3), (2, 2), (0, 4), (4, 4), (4, 0)]
)
def test_place_mines_randomly_without_initial_position(
    empty_field: list[list[int]], initial_pos: tuple[int, int]
):
    engine.place_mines(empty_field, 15, initial_pos)
    ir, ic = initial_pos
    assert empty_field[ir][ic] == 0


@pytest.mark.parametrize(
    "width,height", [(5, 5), (10, 10), (15, 10), (20, 20), (20, 5)]
)
def test_reject_mine_count_too_small(width: int, height: int):
    field = engine.init_minefield(width, height)
    with pytest.raises(ValueError):
        engine.place_mines(field, (width * height) // 5 - 1)


@pytest.mark.parametrize(
    "width,height", [(5, 5), (10, 10), (15, 10), (20, 20), (20, 5)]
)
def test_reject_mine_count_too_large(width: int, height: int):
    field = engine.init_minefield(width, height)
    with pytest.raises(ValueError):
        engine.place_mines(field, (width * height) // 3 + 1)


@pytest.mark.parametrize(
    "width,height,mmr",
    [(5, 5, 5), (10, 10, 20), (20, 20, 80), (5, 20, 20), (20, 5, 20)],
)
def test_accept_mine_count_at_min_limit(width: int, height: int, mmr: int):
    field = engine.init_minefield(width, height)
    engine.place_mines(field, mmr)
    assert sum(1 for row in field for cell in row if cell == MINE_VALUE) == mmr


@pytest.mark.parametrize(
    "width,height,mmr",
    [(5, 5, 8), (10, 10, 33), (20, 20, 133), (5, 20, 33), (20, 5, 33)],
)
def test_accept_mine_count_at_max_limit(width: int, height: int, mmr: int):
    field = engine.init_minefield(width, height)
    engine.place_mines(field, mmr)
    assert sum(1 for row in field for cell in row if cell == MINE_VALUE) == mmr


@pytest.fixture
def mined_field():  # sera déplacé plus tard
    return [
        [9, 0, 0, 0, 0, 9],
        [0, 0, 0, 0, 0, 0],
        [9, 0, 9, 9, 0, 9],
        [0, 0, 9, 0, 0, 0],
        [9, 0, 0, 0, 0, 9],
    ]


@pytest.mark.parametrize(
    "row,col,expected",
    [
        (0, 1, 1),
        (1, 1, 3),
        (3, 3, 3),
        (1, 4, 3),
        (3, 1, 4),
        (4, 2, 1),
        (1, 0, 2),
        (3, 5, 2),
    ],
)
def test_count_neighboring_mines(
    mined_field: list[list[int]], row: int, col: int, expected: int
):
    assert engine.count_neighboring_mines(mined_field, row, col) == expected
