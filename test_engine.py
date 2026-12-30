import pytest

import engine
from engine import FLAGGED, HIDDEN, MINE_VALUE, REVEALED

# ----------------------------------- FIXTURES ------------------------------------------------------------
# Base fields used by multiple tests

@pytest.fixture
def empty_field() -> list[list[tuple[int, str]]]:
    return engine.init_minefield(5, 10)


@pytest.fixture
def mined_field() -> list[list[tuple[int, str]]]:
    return [
        [
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
        ],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
        ],
        [
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
        ],
        [
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
        ],
    ]


@pytest.fixture
def reveal_field() -> list[list[tuple[int, str]]]:
    return [
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [
            (0, HIDDEN),
            (4, REVEALED),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
        ],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
    ]


@pytest.fixture
def flagged_field() -> list[list[tuple[int, str]]]:
    return [
        [
            (MINE_VALUE, FLAGGED),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
        ],
        [(0, HIDDEN), (0, FLAGGED), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
        ],
        [
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
        ],
        [
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
        ],
    ]


# Specialized game states (used by specific test cases)

@pytest.fixture
def cascade_field() -> list[list[tuple[int, str]]]:
    return [
        [
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
        ],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (MINE_VALUE, HIDDEN)],
    ]


@pytest.fixture
def won_field() -> list[list[tuple[int, str]]]:
    return [
        [
            (MINE_VALUE, FLAGGED),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, FLAGGED),
        ],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [
            (MINE_VALUE, FLAGGED),
            (0, HIDDEN),
            (MINE_VALUE, FLAGGED),
            (MINE_VALUE, FLAGGED),
            (0, HIDDEN),
            (MINE_VALUE, FLAGGED),
        ],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [
            (MINE_VALUE, FLAGGED),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, FLAGGED),
        ],
    ]


@pytest.fixture
def loose_field() -> list[list[tuple[int, str]]]:
    return [
        [
            (MINE_VALUE, REVEALED),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
        ],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
        ],
        [
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
        ],
        [
            (MINE_VALUE, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (MINE_VALUE, HIDDEN),
        ],
    ]


# ----------------------------------------- TESTS ---------------------------------------------------------


def test_init_minefield_square():
    assert engine.init_minefield() == [
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
    ]


def test_init_minefield_rect_field():
    assert engine.init_minefield(6, 5) == [
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
        [(0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN), (0, HIDDEN)],
    ]


@pytest.mark.parametrize("width,height", [(5, 5), (5, 20), (20, 5), (20, 20)])
def test_init_minefield_boundaries(width: int, height: int):
    field = engine.init_minefield(width, height)
    assert len(field) == height, "Height boundary mismatch"
    assert len(field[0]) == width, "Width boundary mismatch"
    assert all(cell[0] == 0 for line in field for cell in line), "Wrong initialization"


@pytest.mark.parametrize("width,height", [(1, 1), (21, 21), (2, 30), (30, 2)])
def test_reject_invalid_dimensions(width: int, height: int):
    with pytest.raises(ValueError):
        engine.init_minefield(width, height)


@pytest.mark.parametrize(
    "row,col", [(2, 2), (3, 0), (0, 3), (0, 0), (4, 4), (0, 4), (4, 0)]
)
def test_place_one_mine_on_field(
    empty_field: list[list[tuple[int, str]]], row: int, col: int
):
    engine._place_mine(empty_field, row, col)
    assert empty_field[row][col] == (MINE_VALUE, HIDDEN)


def test_place_ten_mines_on_field(empty_field: list[list[tuple[int, str]]]):
    mines = 10
    engine.place_mines(empty_field, mines)
    assert (
        sum(1 for row in empty_field for cell in row if cell == (MINE_VALUE, HIDDEN))
        == mines
    )


def test_place_mines_randomly_on_minefield():
    pos_list = []
    for _ in range(5):
        field = engine.init_minefield(5, 5)  # déjà testé
        engine.place_mines(field, 5)
        pos = {
            (r, c)
            for r in range(5)
            for c in range(5)
            if field[r][c] == (MINE_VALUE, HIDDEN)
        }
        pos_list.append(pos)

    assert any(pos_list[i] != pos_list[i + 1] for i in range(len(pos_list) - 1))


@pytest.mark.parametrize(
    "initial_pos", [(0, 0), (1, 3), (2, 2), (0, 4), (4, 4), (4, 0)]
)
def test_place_mines_randomly_without_initial_position(
    empty_field: list[list[tuple[int, str]]], initial_pos: tuple[int, int]
):
    engine.place_mines(empty_field, 15, initial_pos)
    ir, ic = initial_pos
    assert empty_field[ir][ic][0] == 0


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
    "width,height,mine_count",
    [(5, 5, 5), (10, 10, 20), (20, 20, 80), (5, 20, 20), (20, 5, 20)],
)
def test_accept_mine_count_at_min_limit(width: int, height: int, mine_count: int):
    field = engine.init_minefield(width, height)
    engine.place_mines(field, mine_count)
    assert (
        sum(1 for row in field for cell in row if cell == (MINE_VALUE, HIDDEN))
        == mine_count
    )


@pytest.mark.parametrize(
    "width,height,mine_count",
    [(5, 5, 8), (10, 10, 33), (20, 20, 133), (5, 20, 33), (20, 5, 33)],
)
def test_accept_mine_count_at_max_limit(width: int, height: int, mine_count: int):
    field = engine.init_minefield(width, height)
    engine.place_mines(field, mine_count)
    assert (
        sum(1 for row in field for cell in row if cell == (MINE_VALUE, HIDDEN))
        == mine_count
    )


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
    mined_field: list[list[tuple[int, str]]], row: int, col: int, expected: int
):
    assert engine.count_neighboring_mines(mined_field, row, col) == expected


@pytest.mark.parametrize(
    "row,col,expected",
    [
        (0, 1, (1, REVEALED)),
        (1, 1, (3, REVEALED)),
        (3, 3, (3, REVEALED)),
        (1, 4, (3, REVEALED)),
        (0, 0, (MINE_VALUE, REVEALED)),
        (0, 5, (MINE_VALUE, REVEALED)),
        (4, 5, (MINE_VALUE, REVEALED)),
    ],
)
def test_reveal_cell(
    mined_field: list[list[tuple[int, str]]],
    row: int,
    col: int,
    expected: tuple[int, str],
):
    engine.reveal_cell(mined_field, row, col)
    assert mined_field[row][col] == expected


def test_refuse_reveal_cell_already_revealed(reveal_field: list[list[tuple[int, str]]]):
    with pytest.raises(ValueError):
        engine.reveal_cell(reveal_field, 2, 1)


@pytest.mark.parametrize("row,col", [(-1, 0), (0, -1), (7, 0), (0, 6), (7, 7)])
def test_refuse_reveal_off_bounds_cells(
    reveal_field: list[list[tuple[int, str]]], row: int, col: int
):
    with pytest.raises(ValueError):
        engine.reveal_cell(reveal_field, 50, 50)


def test_cascade_reveal(cascade_field: list[list[tuple[int, str]]]):
    # Révéler (1, 2) - cellule avec 0 mines voisines
    engine.reveal_cell(cascade_field, 1, 2)

    # Zone cascadée depuis (1, 2)
    assert cascade_field[1][2] == (0, REVEALED)
    assert cascade_field[2][2] == (0, REVEALED)
    # (0, 1) a 1 mine voisine (la mine en (0, 0)) - cascade s'arrête
    assert cascade_field[0][1] == (1, REVEALED)

    # Mines restent HIDDEN
    assert cascade_field[0][0] == (MINE_VALUE, HIDDEN)
    assert cascade_field[3][4] == (MINE_VALUE, HIDDEN)

    # Zone NON-CASCADÉE reste HIDDEN
    assert cascade_field[0][4] == (MINE_VALUE, HIDDEN)  # Mine isolée


def test_reveal_mine_reveals_all_mines(mined_field: list[list[tuple[int, str]]]):
    # 9 0 0 0 0 9
    # 0 0 0 0 0 0
    # 9 0 9 9 0 9
    # 0 0 0 0 0 0
    # 9 0 0 0 0 9
    engine.reveal_cell(mined_field, 0, 0)

    assert all(
        [
            mined_field[r][c] == (MINE_VALUE, REVEALED)
            for r, c in [(0, 0), (0, 5), (2, 0), (2, 2), (2, 3), (2, 5), (4, 0), (4, 5)]
        ]
    )


@pytest.mark.parametrize("row,col", [(0, 0), (1, 1)])
def test_flag_cell(mined_field: list[list[tuple[int, str]]], row: int, col: int):
    engine.flag_cell(mined_field, row, col)
    assert mined_field[row][col][1] == FLAGGED


@pytest.mark.parametrize("row,col", [(0, 0), (1, 1)])
def test_unflag_cell(flagged_field: list[list[tuple[int, str]]], row: int, col: int):
    engine.flag_cell(flagged_field, row, col, unflag=True)
    assert flagged_field[row][col][1] == HIDDEN


def test_reject_flag_revealed_cell(reveal_field: list[list[tuple[int, str]]]):
    with pytest.raises(ValueError):
        engine.flag_cell(reveal_field, 2, 1)


@pytest.mark.parametrize("row,col", [(-1, 0), (0, -1), (7, 7)])
def test_reject_flag_off_bounds(
    reveal_field: list[list[tuple[int, str]]], row: int, col: int
):
    with pytest.raises(ValueError):
        engine.flag_cell(reveal_field, row, col)


def test_game_is_won(won_field: list[list[tuple[int, str]]]):
    assert engine.is_won(won_field) == True


def test_game_is_lost(loose_field: list[list[tuple[int, str]]]):
    assert engine.is_lost(loose_field) == True


def test_flag_cell_decrement_flag_count(flagged_field: list[list[tuple:int, str]]):
    assert engine.flag_cell(flagged_field, 2, 0) == 6


def test_unflag_cell_increment_flag_count(flagged_field: list[list[tuple[int, str]]]):
    assert engine.flag_cell(flagged_field, 0, 0, unflag=True) == 8


def test_reject_place_flag_if_no_flag_remains():
    field = [
        [
            (9, FLAGGED),
            (0, FLAGGED),
            (0, HIDDEN),
            (0, HIDDEN),
            (9, HIDDEN),
        ],
        [
            (0, FLAGGED),
            (0, FLAGGED),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
        ],
        [
            (9, FLAGGED),
            (0, HIDDEN),
            (9, HIDDEN),
            (0, HIDDEN),
            (9, HIDDEN),
        ],
        [
            (0, FLAGGED),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
        ],
        [
            (9, FLAGGED),
            (0, HIDDEN),
            (0, HIDDEN),
            (0, HIDDEN),
            (9, HIDDEN),
        ],
    ]
    with pytest.raises(ValueError):
        engine.flag_cell(field, 2, 2)


def test_reject_unflag_non_flagged_cell(mined_field: list[list[tuple[int, str]]]):
    with pytest.raises(ValueError):
        engine.flag_cell(mined_field, 2, 2, unflag=True)


def test_reject_reveal_flagged_cell(flagged_field: list[list[tuple[int, str]]]):
    with pytest.raises(ValueError):
        engine.reveal_cell(flagged_field, 0, 0)


def test_reject_unflag_revealed_cell(reveal_field: list[list[tuple[int, str]]]):
    with pytest.raises(ValueError):
        engine.flag_cell(reveal_field, 2, 1, unflag=True)
