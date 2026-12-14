# https://www.geeksforgeeks.org/problems/find-length-of-loop/1

''' Structure of Linked List Node
class Node:
    def __init__(self, data): 
        self.data = data
        self.next = None
'''
class Solution:
    def lengthOfLoop(self, head):
        #code here
        slow = head
        fast = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:  # means there is a loop. -> ab loop milne pe slow or fast pointer ko aage badhao jab tak to firse loop ke start pe nahi bohochta.
                count = 1
                slow = slow.next
                while slow != fast:
                    count+=1
                    slow = slow.next
                return count
        return 0