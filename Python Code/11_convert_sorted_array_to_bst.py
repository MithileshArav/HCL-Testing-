# Problem: Convert Sorted Array to Binary Search Tree
# Platform: LeetCode #108
# Difficulty: Easy
# Concept: Tree, Divide and Conquer, Recursion
#
# Convert a sorted array to a height-balanced BST.
# Always pick the middle element as the root to ensure balance.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def sorted_array_to_bst(nums):
    if not nums:
        return None
    mid = len(nums) // 2
    node = TreeNode(nums[mid])
    node.left = sorted_array_to_bst(nums[:mid])
    node.right = sorted_array_to_bst(nums[mid + 1:])
    return node

def inorder(root):
    if not root:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)

if __name__ == "__main__":
    bst = sorted_array_to_bst([-10, -3, 0, 5, 9])
    print("Root:", bst.val)             # 0 (middle element)
    print("Inorder:", inorder(bst))     # [-10, -3, 0, 5, 9]

    bst2 = sorted_array_to_bst([1, 3])
    print("Root:", bst2.val)            # 3
