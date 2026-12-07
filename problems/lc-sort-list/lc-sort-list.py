# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        temp = head
        res = []
        while temp:
            res.append(temp.val)
            temp = temp.next
        h = None
        res = sorted(res)
        
        i = 0
        temp = head
        while temp:
            temp.val = res[i]
            i+=1
            temp = temp.next
        return head