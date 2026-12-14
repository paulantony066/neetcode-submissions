# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:


        def remove(root,target):

            if not root:
                return None

            root.left=remove(root.left,target)
            root.right=remove(root.right,target)

            if not root.left and not root.right and root.val==target:
                return None
            return root
        
        return remove(root,target)