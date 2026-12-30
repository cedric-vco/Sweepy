import pytest

import engine


def test_square_field():
    assert engine.init_minefield() == [
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
    ]


def test_rect_field():
    assert engine.init_minefield(6, 5) == [
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
    ]


@pytest.mark.parametrize("width,height", [(5, 5), (5, 20), (20, 5), (20, 20)])
def test_minefield_boundaries(width: int, height: int):
    field = engine.init_minefield(width, height)
    assert len(field) == height, "Height boundary mismatch"
    assert len(field[0]) == width, "Width boundary mismatch"
    assert all(cell == 0 for line in field for cell in line), "Wrong initialization"


@pytest.mark.parametrize("width,height", [(1, 1), (21, 21), (2, 30), (30, 2)])
def test_reject_invalid_dimensions(width: int, height: int):
    with pytest.raises(ValueError):
        engine.init_minefield(width, height)
