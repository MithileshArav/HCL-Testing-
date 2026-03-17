# Problem: Place N Cameras Without Conflict on Blocked Grid
# Platform: HackerRank
# Concept: Backtracking, N-Queens variant
#
# Place N cameras on an N×N grid avoiding blocked cells such that
# no two cameras share the same row, column, or diagonal.

def place_cameras(n, blocked):
    blocked_set = set(map(tuple, blocked))
    board = []

    def is_safe(row, col):
        for r, c in board:
            if c == col or abs(r - row) == abs(c - col):
                return False
        return True

    def solve(row):
        if row == n:
            return True
        for col in range(n):
            if (row, col) not in blocked_set and is_safe(row, col):
                board.append((row, col))
                if solve(row + 1):
                    return True
                board.pop()
        return False

    if solve(0):
        return board
    return []

if __name__ == "__main__":
    result = place_cameras(4, [])
    print("4 cameras placed at:", result)
    result2 = place_cameras(4, [(0, 1)])
    print("4 cameras (with block at (0,1)):", result2)
