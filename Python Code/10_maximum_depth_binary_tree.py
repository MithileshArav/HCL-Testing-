# Problem: Maximum Depth of Binary Tree
# Platform: LeetCode #104
# Difficulty: Easy
# Concept: Tree, DFS, Recursion
#
# Return the maximum depth of a binary tree —
# the number of nodes along the longest path from root to leaf.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

if __name__ == "__main__":
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(max_depth(root))   # 3

    root2 = TreeNode(1, None, TreeNode(2))
    print(max_depth(root2))  # 2

    print(max_depth(None))   # 0
