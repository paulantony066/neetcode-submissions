"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old_to_new={}

        curr=head

        if not head:
            return None

        while curr:
            newnode=Node(x=curr.val)
            old_to_new[curr]=newnode
            curr=curr.next
        
        curr=head

        while curr:
            newnode=old_to_new[curr]
            newnode.next=old_to_new.get(curr.next,None)
            newnode.random=old_to_new.get(curr.random,None)
            curr=curr.next

        return old_to_new[head]
        

