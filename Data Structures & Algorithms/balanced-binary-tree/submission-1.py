# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:


        self.balanced = True 


        def get_balanced(root):

            # if height is None, we are adding so just make it 0. If you make None, x + None will get an error 
            if root is None:
                return 0 
 
            left = get_balanced(root.left)
            right = get_balanced(root.right)

            if abs(right - left) > 1:  # if rights height and left height are every > 1 get False. By the time that line runs, both recursive calls r completely finished
                self.balanced = False

            return max(left + 1, right + 1) # the longest path down
            # (left + 1, right + 1) -> gets left and right FROM root 
            
        get_balanced(root)
        return self.balanced

        