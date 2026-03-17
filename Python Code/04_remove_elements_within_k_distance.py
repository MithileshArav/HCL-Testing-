# Problem: Remove Elements Within K Distance
# Platform: HackerRank
# Concept: Arrays, Greedy
#
# Remove elements from a list so that no two remaining elements
# are within k index positions of each other.

def remove_within_k_distance(arr, k):
    if not arr:
        return []
    result = [arr[0]]
    last_idx = 0
    for i in range(1, len(arr)):
        if i - last_idx > k:
            result.append(arr[i])
            last_idx = i
    return result

if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 6, 7]
    k = 2
    print("Input:", arr, "K:", k)
    print("Output:", remove_within_k_distance(arr, k))  # [1, 4, 7]
