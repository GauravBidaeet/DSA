# https://www.geeksforgeeks.org/problems/remove-duplicates-from-a-sorted-doubly-linked-list/1

# class Node:
#     def __init__(self, value):
#         self.data = value  # value stored in node
#         self.next = None
#         self.prev = None

class Solution:
    def removeDuplicates(self, headRef):
        # code here
        node_occurance = {}
        curr = headRef
        while curr:
            if curr.data in node_occurance:
                curr.prev.next = curr.next
                if curr.next:
                    curr.next.prev = curr.prev
            else:
                node_occurance[curr.data] = 1
            
            curr = curr.next
        
        return headRef