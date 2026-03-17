# Problem: Find the Smallest Missing Positive Integer
# Platform: HackerRank
# Concept: Hashing, Sets
#
# Given an unsorted array, find the smallest positive integer
# not present in the array.

def smallest_missing_positive(arr):
    s = set(arr)
    i = 1
    while i in s:
        i += 1
    return i

if __name__ == "__main__":
    print(smallest_missing_positive([3, 4, -1, 1]))   # 2
    print(smallest_missing_positive([1, 2, 3]))        # 4
    print(smallest_missing_positive([7, 8, 9, 11]))    # 1
