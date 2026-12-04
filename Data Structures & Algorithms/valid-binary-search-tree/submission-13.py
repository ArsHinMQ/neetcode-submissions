# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def check(node: TreeNode, l_limit: float = float("-inf"), r_limit: float = float("inf")):
            if not node:
                return True
            if node.left:
                if node.left.val >= node.val or node.left.val <= l_limit:
                    return False
            if node.right:
                if node.right.val <= node.val or node.right.val >= r_limit:
                    return False
            return check(node.left, l_limit, min(node.val, r_limit)) and check(node.right, max(l_limit, node.val), r_limit)

        return check(root)