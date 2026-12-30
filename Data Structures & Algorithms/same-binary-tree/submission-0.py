# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        

        # 1. both empty: they match
        if not p and not q:
            return True

        # 2. only one is empty: different shapes
        if not p or not q:
            return False


        # recursion 1 -> once we hit left, we pause and go and do everything above it. everything below needs to wait for recursion to finish 
        # left and right will either be equal to true or false. once we hit a bride we run the two if staments per loop until recursion is done and we rest at 
        # whatever value we were given. varaible is than set equal to it. 
        left = self.isSameTree(p.left, q.left)
        right = self.isSameTree(p.right, q.right)


        # recursion for left and right are done 
        # 3. both exist, but the values differ
        if p.val != q.val:
            return False


        # combines the two results into one True or False
        return left and right 


        