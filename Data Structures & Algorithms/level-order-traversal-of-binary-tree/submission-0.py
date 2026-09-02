# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
       
       from collections import deque
       res = []
       if root == None:

        return res
        
       queue = deque()

       queue.append(root)

       while queue:

        level_size = len(queue)
        temp_result = []

        for _ in range(level_size):

            node = queue.popleft()

            if node.left:

                queue.append(node.left)

            if node.right:

                queue.append(node.right)

            temp_result.append(node.val)

        res.append(temp_result)

       return res
        

    

       