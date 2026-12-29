# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        # so we nee to make sure that te nodes from left and right differ by 1 

        self.balanced = True 

        def get_balanced(root):

            if root is None:
                return 0 # we return 0 if we r adding, figure out 

            left = get_balanced(root.left)
            right = get_balanced(root.right)

            if abs(right - left) > 1:  # we need to figure this out 
                self.balanced = False

            return max(left, right) + 1 # this is something we need to figure out 

            
        get_balanced(root)
        return self.balanced

        