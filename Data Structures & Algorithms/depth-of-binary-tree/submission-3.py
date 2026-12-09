# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        max_depth=float('-inf')
        level=0

        q=deque()

        if not root:
            return 0

        q.append(root)

        while q:
            
            size=len(q)
            for _ in range(size):
                node=q.popleft()

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            level+=1




        return level

        