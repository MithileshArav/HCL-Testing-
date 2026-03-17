# Problem: Search Insert Position
# Platform: LeetCode #35
# Difficulty: Easy
# Concept: Binary Search
#
# Given a sorted array and a target value, return the index if found.
# If not found, return the index where it would be inserted.

def search_insert(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo

if __name__ == "__main__":
    print(search_insert([1, 3, 5, 6], 5))   # 2 (found at index 2)
    print(search_insert([1, 3, 5, 6], 2))   # 1 (insert between 1 and 3)
    print(search_insert([1, 3, 5, 6], 7))   # 4 (insert at end)
    print(search_insert([1, 3, 5, 6], 0))   # 0 (insert at beginning)
