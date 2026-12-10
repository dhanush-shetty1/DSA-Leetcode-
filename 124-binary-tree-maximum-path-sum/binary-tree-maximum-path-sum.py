# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        ans=float('-inf')

        def check(node):
            nonlocal ans
            if node is None:
                return 0

            lh=check(node.left)
            if lh<0:
                lh=0
            
            rh=check(node.right)
            if rh<0:
                rh=0
            
            ans=max(ans,node.val+lh+rh)

            return node.val+max(lh,rh)
        
        check(root)
        return ans
        