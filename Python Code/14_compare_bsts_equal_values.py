# Problem: Compare BSTs for Equal Values but Different Structure
# Platform: HackerRank
# Concept: Tree Traversal, Sets
#
# Check if two BSTs contain the same set of values
# regardless of their tree structure.

class BSTNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def get_all_values(root):
    if root is None:
        return set()
    return {root.val} | get_all_values(root.left) | get_all_values(root.right)

def compare_bsts(root1, root2):
    return get_all_values(root1) == get_all_values(root2)

if __name__ == "__main__":
    # BST1: 2 as root, children 1 and 3
    r1 = BSTNode(2)
    r1.left = BSTNode(1)
    r1.right = BSTNode(3)

    # BST2: 1 as root, right chain 2→3 (different structure)
    r2 = BSTNode(1)
    r2.right = BSTNode(2)
    r2.right.right = BSTNode(3)

    print("Same values?", compare_bsts(r1, r2))   # True

    r3 = BSTNode(1)
    r3.right = BSTNode(4)
    print("Same values?", compare_bsts(r1, r3))   # False
