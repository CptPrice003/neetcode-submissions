# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        if (root.left == p and root.right == q) or (root.left == q and root.right == p):

            return root

        q_track = []
        p_track = []
        
        self.dfs(root, p, p_track)
        self.dfs(root, q, q_track)

        res = [x for x in p_track if x in q_track]

        return res[len(res) - 1]

    def dfs(self, root, target, track):

        if root == None:

            return False

        if root == target:

            track.append(root)
            return True

        track.append(root)
        found = self.dfs(root.left, target, track) or self.dfs(root.right, target, track)

        if found:

            return True

        else:
            track.pop()

            return False




    

    


        
        