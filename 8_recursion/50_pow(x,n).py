# https://leetcode.com/problems/powx-n/description/

class Solution:
    def myPow(self, x: float, n: int) -> float:
        def helper(x, n):
            if x == 0:
                return 0
            if n == 0:
                return 1
            res = helper(x, n//2)
            res = res * res
            return x * res if n % 2 else res
        res = helper(x, abs(n))
        return res if n>=0 else 1/res

# Working: Find xⁿ by computing x^(n//2) once and multiplying it by itself (e.g. 2¹⁰ = 2⁵ · 2⁵).
# If n is odd, n//2 loses one x, so multiply one extra x back in (e.g. 2⁵ = 2² · 2² · 2).