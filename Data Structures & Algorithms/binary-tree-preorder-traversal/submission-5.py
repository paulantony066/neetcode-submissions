# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:


        stck=[root]
        if not root:
            return []
        res=[]

        curr=root

        while stck:
            curr=stck.pop()
            res.append(curr.val)
            if curr.right:
                stck.append(curr.right)

            if curr.left:
                stck.append(curr.left)
            
        return res
        