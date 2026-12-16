# https://www.geeksforgeeks.org/problems/reverse-a-doubly-linked-list/1

""" Structure of Doubly Linked List Node
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
        self.prev = None
"""

class Solution:
    def reverse(self, head):
        # code here
        prev = None
        curr = head
        while curr is not None:
            next = curr.next
            curr.next = prev
            curr.prev = next
            prev = curr
            curr = next
        return prev
            
        