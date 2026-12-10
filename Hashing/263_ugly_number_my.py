# https://leetcode.com/problems/ugly-number/
# solution: For each number from 2 to n, if it divides n and is prime, check whether it's in {2, 3, 5}. If any such prime factor is not in the set, n is not ugly; if all of them are, n is ugly.

class Solution(object):
    def isPrime(self, n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5)+1):
            if n%i == 0:
                return False
        return True

    def isUgly(self, n):
        primes = set({2,3,5})
        if n<=0:
            return False
        for i in range(2, n+1):
            factor = 0
            if n%i == 0:
                factor = i
            if self.isPrime(factor):
                if factor not in primes:
                    return False
        return True

# passed 516 / 1013 testcases, but got TLE error for large input, so need to optimize the solution