# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:


        

        def rev(curr):
            prev=None
            while curr:
                nxt=curr.next
                curr.next=prev
                prev=curr
                curr=nxt
            return prev
        
        head2=rev(head)

        curr=head2

        cnt=1
        prev=None

        while curr:
            if cnt==n:
                break
            cnt+=1
            prev=curr
            curr=curr.next
    
        if prev==None:
            head2=curr.next
        else:
            prev.next=curr.next


        
        return rev(head2)

        
        


        


        
        



        