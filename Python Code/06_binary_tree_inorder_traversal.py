# Problem: Binary Tree Inorder Traversal
# Platform: LeetCode #94
# Difficulty: Easy
# Concept: Tree, DFS, Recursion
#
# Return the inorder traversal of a binary tree's node values.
# Inorder: Left → Root → Right

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def inorder_traversal(root):
    result = []
    def dfs(node):
        if node:
            dfs(node.left)
            result.append(node.val)
            dfs(node.right)
    dfs(root)
    return result

if __name__ == "__main__":
    # Tree: 1 -> right: 2 -> left: 3
    root = TreeNode(1)
    root.right = TreeNode(2)
    root.right.left = TreeNode(3)
    print(inorder_traversal(root))   # [1, 3, 2]

    # Tree: 1, left: 2, right: 3
    root2 = TreeNode(1, TreeNode(2), TreeNode(3))
    print(inorder_traversal(root2))  # [2, 1, 3]
