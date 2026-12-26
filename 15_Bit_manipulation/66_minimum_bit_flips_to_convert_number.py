# https://leetcode.com/problems/minimum-bit-flips-to-convert-number/description/

class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        ans = start ^ goal
        # now count 1's in ans, that's our output
        count = 0
        for i in range(0,32):
            if ans & (1 << i) != 0:
                count+=1 
        return count