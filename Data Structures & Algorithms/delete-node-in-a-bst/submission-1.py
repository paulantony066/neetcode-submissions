# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        

        if not root:
            return None

        curr=root
        parent=None

        while curr and curr.val!=key:
            parent=curr
            if key>curr.val:
                curr=curr.right
            else:
                curr=curr.left
        if curr==None:
            return root

        if curr.left and curr.right:

            succ_parent=curr
            succ=curr.right
            while succ.left:
                succ_parent=succ
                succ=succ.left
            curr.val=succ.val

            parent=succ_parent
            curr=succ
        

        if curr.left:
            child=curr.left
        else:
            child=curr.right

        if not parent:
            return child

        if parent.left==curr:
            parent.left=child
        else:
            parent.right=child

        return root

        