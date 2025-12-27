# test_aoc_2025_01.py

import pathlib
import pytest
import aoc_2025_01 as aoc

PUZZLE_DIR = pathlib.Path(__file__).parent

@pytest.fixture
def example1():
    puzzle_input = (PUZZLE_DIR / "example1.txt").read_text().strip()
    return aoc.parse(puzzle_input)

def test_parse_example1(example1):
    """Test that input is parsed properly."""
    assert example1 == [('L', 68), ('L', 30), ('R', 48), ('L', 5), ('R', 60), ('L', 55), ('L', 1), ('L', 99), ('R', 14), ('L', 82)]

def test_part1_example1(example1):
    """Test part 1 on example input."""
    assert aoc.part1(example1) == 3

def test_part2_example1(example1):
    """Test part 2 on example input."""
    assert aoc.part2(example1) == 6