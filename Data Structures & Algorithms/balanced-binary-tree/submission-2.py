# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        

        def bal(node,boo):
            if node==None:
                return 0

            l_height=bal(node.left,boo)
            r_height=bal(node.right,boo)

            if abs(l_height-r_height)>1:
                boo[0]=False

            return 1+max(l_height,r_height)
        boo=[True]
        bal(root,boo)
        
        return boo[0]