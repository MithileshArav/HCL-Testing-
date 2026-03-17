# Problem: Height of Binary Search Tree
# Platform: HackerRank
# Concept: Binary Tree, DFS, Recursion
#
# Find the height of a BST (number of edges on the longest
# path from root to a leaf node). Empty tree has height -1.

class BSTNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def insert_bst(root, val):
    if root is None:
        return BSTNode(val)
    if val < root.val:
        root.left = insert_bst(root.left, val)
    else:
        root.right = insert_bst(root.right, val)
    return root

def bst_height(root):
    if root is None:
        return -1  # edge count: empty = -1
    return 1 + max(bst_height(root.left), bst_height(root.right))

if __name__ == "__main__":
    root = None
    for val in [3, 1, 5, 0, 2]:
        root = insert_bst(root, val)
    print("BST Height:", bst_height(root))  # 2

    root2 = None
    for val in [5, 3, 7, 1, 4, 6, 8]:
        root2 = insert_bst(root2, val)
    print("BST Height:", bst_height(root2))  # 2
