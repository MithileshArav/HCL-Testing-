# Problem: Ways to Fill Slots with Single or Double Coverage
# Platform: HackerRank
# Concept: Dynamic Programming, Fibonacci Pattern
#
# Count ways to fill n slots where each step covers
# 1 or 2 slots (like tiling a 1xN board with 1x1 and 1x2 tiles).

def ways_to_fill_slots(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 2
    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]

if __name__ == "__main__":
    for i in range(1, 8):
        print(f"n={i} → {ways_to_fill_slots(i)} ways")
    # n=1→1, n=2→2, n=3→3, n=4→5, n=5→8
