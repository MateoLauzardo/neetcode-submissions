# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        answer = []

        # edge case 
        if root is None:
            return [] 
            
        # creating your dequeue
        queue = deque([root])

        while queue:
            
            level_size = len(queue)
            level = []

            for i in range(level_size):

                node = queue.popleft() # the value we pop from the our current que
                level.append(node.val) # we add to level

                # adding new values to q to keep while loop alive 
                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

                
            answer.append(level)


        return answer 
            

