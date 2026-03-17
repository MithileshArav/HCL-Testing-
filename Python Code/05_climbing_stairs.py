# Problem: Climbing Stairs
# Platform: LeetCode #70
# Difficulty: Easy
# Concept: Dynamic Programming, Fibonacci Pattern
#
# You are climbing a staircase with n steps.
# Each time you can climb 1 or 2 steps.
# How many distinct ways can you reach the top?

def climb_stairs(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b

if __name__ == "__main__":
    for i in range(1, 8):
        print(f"n={i} → {climb_stairs(i)} ways")
    # n=1→1, n=2→2, n=3→3, n=4→5, n=5→8
