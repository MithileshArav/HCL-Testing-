# Problem: Count Number Pairs
# Platform: HackerRank
# Concept: HashMap, Counting
#
# Count pairs (i, j) where i < j and arr[i] + arr[j] == target.

def count_number_pairs(arr, target):
    count = 0
    seen = {}
    for num in arr:
        complement = target - num
        if complement in seen:
            count += seen[complement]
        seen[num] = seen.get(num, 0) + 1
    return count

if __name__ == "__main__":
    print(count_number_pairs([1, 5, 3, 3, 3], 6))   # 4
    print(count_number_pairs([1, 2, 3, 4, 5], 6))    # 2
    print(count_number_pairs([0, 0, 0, 0], 0))        # 6
