# Problem: Binary Tree Postorder Traversal
# Platform: LeetCode #145
# Difficulty: Easy
# Concept: Tree, DFS, Recursion
#
# Return the postorder traversal of a binary tree's node values.
# Postorder: Left → Right → Root

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def postorder_traversal(root):
    result = []
    def dfs(node):
        if node:
            dfs(node.left)
            dfs(node.right)
            result.append(node.val)
    dfs(root)
    return result

if __name__ == "__main__":
    # Tree: 1 -> right: 2 -> left: 3
    root = TreeNode(1)
    root.right = TreeNode(2)
    root.right.left = TreeNode(3)
    print(postorder_traversal(root))   # [3, 2, 1]

    root2 = TreeNode(1, TreeNode(2), TreeNode(3))
    print(postorder_traversal(root2))  # [2, 3, 1]
