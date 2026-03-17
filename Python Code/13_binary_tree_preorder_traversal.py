# Problem: Binary Tree Preorder Traversal
# Platform: LeetCode #144
# Difficulty: Easy
# Concept: Tree, DFS, Recursion
#
# Return the preorder traversal of a binary tree's node values.
# Preorder: Root → Left → Right

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def preorder_traversal(root):
    result = []
    def dfs(node):
        if node:
            result.append(node.val)
            dfs(node.left)
            dfs(node.right)
    dfs(root)
    return result

if __name__ == "__main__":
    # Tree: 1 -> right: 2 -> left: 3
    root = TreeNode(1)
    root.right = TreeNode(2)
    root.right.left = TreeNode(3)
    print(preorder_traversal(root))   # [1, 2, 3]

    root2 = TreeNode(1, TreeNode(2), TreeNode(3))
    print(preorder_traversal(root2))  # [1, 2, 3]
