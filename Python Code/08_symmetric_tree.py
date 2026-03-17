# Problem: Symmetric Tree
# Platform: LeetCode #101
# Difficulty: Easy
# Concept: Tree, Recursion, Mirror Check
#
# Check if a binary tree is a mirror of itself (symmetric around its center).

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def is_symmetric(root):
    def is_mirror(left, right):
        if not left and not right:
            return True
        if not left or not right:
            return False
        return (left.val == right.val and
                is_mirror(left.left, right.right) and
                is_mirror(left.right, right.left))
    return is_mirror(root.left, root.right)

if __name__ == "__main__":
    # Symmetric: [1,2,2,3,4,4,3]
    root = TreeNode(1,
                    TreeNode(2, TreeNode(3), TreeNode(4)),
                    TreeNode(2, TreeNode(4), TreeNode(3)))
    print(is_symmetric(root))   # True

    # Not symmetric: [1,2,2,null,3,null,3]
    root2 = TreeNode(1,
                     TreeNode(2, None, TreeNode(3)),
                     TreeNode(2, None, TreeNode(3)))
    print(is_symmetric(root2))  # False
