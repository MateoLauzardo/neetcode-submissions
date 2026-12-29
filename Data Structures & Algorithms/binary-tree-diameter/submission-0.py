# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        # length of the longest path -> max
        # Maybe we can compute the diameter as we calculate the height of the tree?
        # DFS to calculate the height of the tree.
        
        self.longest_path = 0

        # get height on node at a time
        def get_length_function(root):

            if root is None:
                return 0

            left = get_length_function(root.left)
            right = get_length_function(root.right)

            self.longest_path = max(self.longest_path, left + right)

            return max(left, right) + 1

        
        get_length_function(root) 
        return self.longest_path
  

        



        