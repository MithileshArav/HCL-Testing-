# Problem: Remove Element
# Platform: LeetCode #27
# Difficulty: Easy
# Concept: Two Pointers, In-place Array Modification
#
# Remove all occurrences of val in-place and return the new length.
# Order of remaining elements does not matter.

def remove_element(nums, val):
    k = 0
    for i in range(len(nums)):
        if nums[i] != val:
            nums[k] = nums[i]
            k += 1
    return k

if __name__ == "__main__":
    nums = [3, 2, 2, 3]
    k = remove_element(nums, 3)
    print(f"Length: {k}, Array: {nums[:k]}")   # 2, [2, 2]

    nums2 = [0, 1, 2, 2, 3, 0, 4, 2]
    k2 = remove_element(nums2, 2)
    print(f"Length: {k2}, Array: {nums2[:k2]}")  # 5, [0,1,3,0,4]
