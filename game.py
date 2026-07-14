"""
2048 — a tiny terminal version of the classic sliding-tile puzzle.

Core idea (the trick from my study notes):
    Only ONE move is implemented: "slide left" (merge_row_left).
    Every other direction is expressed as transpose / reverse around it,
    so we never duplicate merge logic for up / down / right.

        move left   ->  merge_row_left
        move right  ->  reverse, merge_row_left, reverse
        move up      ->  transpose, merge_row_left, transpose
        move down   ->  transpose, reverse, merge_row_left, reverse, transpose
"""

import os
import random

SIZE = 4  # the board is SIZE x SIZE (4x4 classic 2048)


# --------------------------------------------------------------------------- #
# Board creation & random spawning
# --------------------------------------------------------------------------- #
def new_board():
    """Create an empty board and drop two starting tiles onto it."""
    board = [[0] * SIZE for _ in range(SIZE)]  # SIZE x SIZE grid of zeros
    spawn(board)
    spawn(board)
    return board


def spawn(board):
    """Put a new tile (90% -> 2, 10% -> 4) on a random empty cell."""
    empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if board[r][c] == 0]
    if not empty:
        return  # board is full, nothing to spawn
    r, c = random.choice(empty)
    board[r][c] = 2 if random.random() < 0.9 else 4


# --------------------------------------------------------------------------- #
# Geometry helpers
# --------------------------------------------------------------------------- #
def transpose(board):
    """Swap rows <-> columns.  zip(*board) pairs up each column."""
    return [list(row) for row in zip(*board)]


def reverse_rows(board):
    """Reverse every row left-to-right (mirror the board horizontally)."""
    return [row[::-1] for row in board]


# --------------------------------------------------------------------------- #
# The one real move: slide a single row to the left
# --------------------------------------------------------------------------- #
def merge_row_left(row):
    """
    Slide one row to the left, merging equal neighbours once.
    Returns (new_row, gained_score).
    """
    tiles = [x for x in row if x != 0]  # drop the empty cells
    merged = []
    score = 0
    i = 0
    while i < len(tiles):
        # if this tile equals the next one, they merge into one doubled tile
        if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:
            merged.append(tiles[i] * 2)
            score += tiles[i] * 2
            i += 2  # skip the tile we just merged in
        else:
            merged.append(tiles[i])
            i += 1
    merged += [0] * (SIZE - len(merged))  # pad the right side back to full width
    return merged, score


# --------------------------------------------------------------------------- #
# Moving the whole board in a direction
# --------------------------------------------------------------------------- #
def move(board, direction):
    """
    Apply a move ('w','a','s','d') and return (new_board, gained, changed).
    'changed' is False when the move did nothing (board looks identical).
    """
    if direction == "w":        # up
        work = transpose(board)
    elif direction == "s":      # down
        work = reverse_rows(transpose(board))
    elif direction == "d":      # right
        work = reverse_rows(board)
    else:                       # 'a' -> left; copy so we don't mutate the input
        work = [list(row) for row in board]

    score = 0
    new_work = []
    for row in work:
        new_row, gained = merge_row_left(row)
        new_work.append(new_row)
        score += gained

    # undo the geometry transform so the board is back in normal orientation
    if direction == "w":
        result = transpose(new_work)
    elif direction == "s":
        result = transpose(reverse_rows(new_work))
    elif direction == "d":
        result = reverse_rows(new_work)
    else:
        result = new_work

    changed = result != board
    return result, score, changed


# --------------------------------------------------------------------------- #
# Win / game-over checks
# --------------------------------------------------------------------------- #
def has_won(board):
    """You win the moment a 2048 tile appears."""
    return any(2048 in row for row in board)


def has_moves(board):
    """True while at least one legal move remains (empty cell or a merge)."""
    for row in board:
        if 0 in row:
            return True
    # horizontal merges
    for row in board:
        for i in range(SIZE - 1):
            if row[i] == row[i + 1]:
                return True
    # vertical merges
    for c in range(SIZE):
        for r in range(SIZE - 1):
            if board[r][c] == board[r + 1][c]:
                return True
    return False


# --------------------------------------------------------------------------- #
# Rendering
# --------------------------------------------------------------------------- #
def draw(board, score):
    """Clear the screen and print the board as a neat grid."""
    os.system("cls" if os.name == "nt" else "clear")
    print(f"  🎮 2048   ⭐ score: {score}")
    print("  ⬆️ w  ⬇️ s  ⬅️ a  ➡️ d   |   q = quit\n")
    line = "  +" + "------+" * SIZE
    for row in board:
        print(line)
        cells = "".join(f"{v:^6}|" if v else "      |" for v in row)
        print("  |" + cells)
    print(line)
    print()


# --------------------------------------------------------------------------- #
# Main loop
# --------------------------------------------------------------------------- #
def main():
    board = new_board()
    score = 0
    won = False

    while True:
        draw(board, score)

        # announce the win once, but let the player keep going
        if not won and has_won(board):
            won = True
            print("  🎉 You made 2048! Keep going for a bigger number~\n")

        if not has_moves(board):
            print("  💀 No moves left — game over!")
            break

        key = input("  Your move > ").strip().lower()
        if key == "q":
            print("  👋 Bye!")
            break
        if key not in ("w", "a", "s", "d"):
            continue  # ignore any other key

        board, gained, changed = move(board, key)
        score += gained
        if changed:
            spawn(board)  # only spawn a new tile if the board actually moved


if __name__ == "__main__":
    main()
