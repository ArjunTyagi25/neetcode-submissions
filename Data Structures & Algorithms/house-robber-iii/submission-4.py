# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        memo = {}
        def rec(node):
            if not node:
                return (0,0)

            child_1 = rec(node.left)
            child_2 = rec(node.right)
            rob = node.val + child_1[1] + child_2[1]
            skip = max(child_1[0], child_1[1]) + max(child_2[0], child_2[1])

            return (rob, skip)

        res = rec(root)
        return max(res[0], res[1])
            