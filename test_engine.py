import pytest

import engine


@pytest.fixture
def empty_field() -> list[list[int]]:
    return engine.init_minefield(5, 5)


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


def test_place_five_mines_on_field(empty_field: list[list[int]]):
    engine.place_mines(empty_field, 5)
    assert sum(1 for row in empty_field for cell in row if cell == 9) == 5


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
    engine.place_mines(empty_field, 20, initial_pos)
    ir, ic = initial_pos
    assert empty_field[ir][ic] == 0
