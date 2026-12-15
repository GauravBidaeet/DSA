# https://leetcode.com/problems/remove-nth-node-from-end-of-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        count = 0
        temp = head
        while temp:
            count += 1
            temp = temp.next
        temp = head
        
        if count == n:
            return head.next

        for i in range(0, count-n):
            if i == (count-n)-1:
                prev = temp
                temp = temp.next
                prev.next = temp.next
                break
            temp = temp.next
    
        return head
