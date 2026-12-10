# https://leetcode.com/problems/happy-number/

class Solution(object):
    def extract_digit(self, n):
        digits = []
        while n>0:
            a = n%10
            digits.append(a)
            n = n//10
        return digits

    def isHappy(self, n):
        hash_table = {}
        num = 0
        while num != 1:
            digits = self.extract_digit(n)
            num = sum(i**2 for i in digits)
            if num in hash_table:
                return False
            else:
                hash_table[num] = 0
            n = num
        return True

# Time complexity: O(log N), Suggested: O(log N)
# Space complexity: O(log N), Suggested: O(1)