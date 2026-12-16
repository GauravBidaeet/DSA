# https://www.geeksforgeeks.org/problems/delete-all-occurrences-of-a-given-key-in-a-doubly-linked-list/1

# Structure of the doubly linked list Node 
# class Node:
#     def __init__(self, x):
#         self.data = x
#         self.next = None
#         self.prev = None

class Solution:
    def deleteAllOccurOfX(self, head, x):
        # code here
        curr = head
        while curr:
            nxt = curr.next          # save before unlinking
            if curr.data == x:
                if curr.prev:
                    curr.prev.next = curr.next
                else:
                    head = curr.next  # deleting the head
                if curr.next:
                    curr.next.prev = curr.prev
            curr = nxt
        return head