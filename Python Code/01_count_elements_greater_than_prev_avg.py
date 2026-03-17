# Problem: Count Elements Greater Than Previous Average
# Platform: HackerRank
# Concept: Arrays, Running Average
#
# Given a list, count how many elements are greater than
# the running average of all previous elements.

def count_greater_than_prev_avg(arr):
    if not arr:
        return 0
    count = 0
    for i in range(1, len(arr)):
        prev_avg = sum(arr[:i]) / i
        if arr[i] > prev_avg:
            count += 1
    return count

if __name__ == "__main__":
    arr = [2, 3, 1, 6, 5]
    print("Input:", arr)
    print("Output:", count_greater_than_prev_avg(arr))  # 3
