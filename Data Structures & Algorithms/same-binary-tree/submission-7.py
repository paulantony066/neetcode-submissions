# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        stck1 = []
        stck2 = []

        res1 = []
        res2 = []

        curr1 = p
        curr2 = q

        while curr1 or curr2 or stck1 or stck2:

            while curr1 or curr2:
                stck1.append(curr1)
                stck2.append(curr2)

                curr1 = curr1.left if curr1 else None
                curr2 = curr2.left if curr2 else None

            node1 = stck1.pop()
            node2 = stck2.pop()

            res1.append(node1.val if node1 else None)
            res2.append(node2.val if node2 else None)

            curr1 = node1.right if node1 else None
            curr2 = node2.right if node2 else None

        return res1 == res2
            
