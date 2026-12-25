# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nextLargerNodes(self, head: ListNode | None) -> list[int]:
        
        stack=[]
        ans=[]
        pre=head
        ind=0
        while pre is not None:
            ans.append(0)

            while stack and stack[-1][0]<pre.val:
                val, index = stack.pop()

                ans[index]=pre.val
                
            stack.append((pre.val,ind))

            pre=pre.next
            ind+=1
        return ans
            

        