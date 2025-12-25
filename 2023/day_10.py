"""
--- Day 10: Pipe Maze ---
"""

import os


def move(curr_pos, next_pos, next_letter):
    i1, j1 = curr_pos
    i2, j2 = next_pos
    match letter:
        case "|":
            if j1 != j2: # Not the same column 
                return None
            else:
                return (i1, j1+1) if j2 > j1


def part_one():
    """--- Part One ---"""

    # Import the input
    file_name = os.path.basename(__file__).split(".")[0]
    with open(f"{file_name}_input.txt", encoding="utf-8") as f:
        lines = f.readlines()
    lines = [line.rstrip("\n") for line in lines]

    start = None
    for i, line in enumerate(lines):
        for j, letter in enumerate(line):
            if letter == "S":
                start = (i, j)


def part_two():
    """--- Part Two ---"""
    pass


def main():
    """Main"""

    day = "--- Day 10: Pipe Maze ---"
    print("-" * len(day))
    print(day)
    print("-" * len(day))

    print("--- Part One ---")
    part_one()

    print("--- Part Two ---")
    part_two()


if __name__ == "__main__":
    main()
