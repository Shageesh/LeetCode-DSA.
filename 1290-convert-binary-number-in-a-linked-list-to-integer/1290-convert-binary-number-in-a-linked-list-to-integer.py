# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: Optional[ListNode]) -> int:
        curr=head
        c=0
        k=''

        while curr:
            c+=1
            curr=curr.next
        curr=head
        c-=1
        t=0
        while curr:
            if curr.val==1:
                
            
                t+=pow(2,c)
            c-=1
            curr=curr.next

        return t