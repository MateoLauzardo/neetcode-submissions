# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:


        # 1. edge case: root is empty, so there's nowhere left to look
        if root is None:
            return False 


        # 2. if the trees match starting here, return True
        if self.isSameTree(root, subRoot):
            return True 


        # 3. otherwise, search both sides
        left = self.isSubtree(root.left, subRoot) # we keep subroot like this cuz we are looking for its head! 
        right = self.isSubtree(root.right, subRoot)

        
        # left and right both get changed from the two checks above and store results 
        return left or right 


    def isSameTree(self, p, q):

        # edge case: 

        # both empty: they match
        if not p and not q:
            return True

        # only one is empty: different shapes
        if not p or not q:
            return False


        # recursion 1 -> once we hit left, we pause and go and do everything above it. everything below needs to wait for recursion to finish 
        # left and right will either be equal to true or false. once we hit a bride we run the two if staments per loop until recursion is done and we rest at 
        # whatever value we were given. varaible is than set equal to it. 
        left = self.isSameTree(p.left, q.left)
        right = self.isSameTree(p.right, q.right)


        # THIS IS WHERE WE ARE CHECKING IF THEY ARE EQUAL TO ANOTHER OR NOT 
        if p.val != q.val:
            return False



        return left and right 
        