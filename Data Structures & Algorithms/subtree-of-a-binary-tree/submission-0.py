# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        if root == None or subRoot == None:
                return False

        elif root.val == subRoot.val:

            # we call the helper function

            flag = self.valid(root, subRoot)
            if flag:

                return True

            else:

                return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

        else:
            # we traverse the next node
            

            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def valid(self, root, subroot):

        if root == None and subroot == None:

            return True

        elif root == None or subroot == None:

            return False

        if root.val != subroot.val:

            return False

        return self.valid(root.left, subroot.left) and self.valid(root.right, subroot.right)

        