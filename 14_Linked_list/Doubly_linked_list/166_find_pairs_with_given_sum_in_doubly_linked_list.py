# https://www.geeksforgeeks.org/problems/find-pairs-with-given-sum-in-doubly-linked-list/1

# Structure of Doubly Linked List Node
'''
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
        self.prev = None
'''

class Solution:
    def givenSumPairs(self, head, target):
        # code here
        output = []
        curr = head
        left = curr
        while curr.next:
            curr = curr.next
        right = curr
        while left.data < right.data:
            if (left.data + right.data) == target:
                output.append([left.data, right.data])
                left = left.next
                right = right.prev
            elif (left.data + right.data) > target:
                right = right.prev
            else:
                left = left.next
        return output