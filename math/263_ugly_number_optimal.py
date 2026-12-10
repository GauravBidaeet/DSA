# https://leetcode.com/problems/ugly-number/description/
# The key idea is that you don't need to find every factor of n. You only need to strip out the allowed ones (2, 3, 5) and check whether anything else is left.
class Solution(object):
    def isUgly(self, n):
        if n<=0:
            return False
        for p in [2,3,5]:
            while n % p == 0:
                n = n // p
        return n == 1

