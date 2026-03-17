# Problem: Custom Fibonacci Sequence
# Platform: HackerRank
# Concept: Dynamic Programming, Iterative
#
# Generate a Fibonacci-like sequence starting with two custom
# seed values and return the nth term.

def custom_fibonacci(a, b, n):
    if n == 1:
        return a
    if n == 2:
        return b
    prev, curr = a, b
    for _ in range(3, n + 1):
        prev, curr = curr, prev + curr
    return curr

if __name__ == "__main__":
    # Sequence: 3, 5, 8, 13, 21 ...
    print(custom_fibonacci(3, 5, 1))   # 3
    print(custom_fibonacci(3, 5, 3))   # 8
    print(custom_fibonacci(3, 5, 5))   # 21
    print(custom_fibonacci(1, 1, 7))   # 13 (classic Fibonacci)
