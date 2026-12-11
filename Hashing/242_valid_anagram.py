# https://leetcode.com/problems/valid-anagram/description/

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        hash_table = {}
        for i in range(len(s)):
            if s[i] in hash_table:
                hash_table[s[i]] += 1
            else:
                hash_table[s[i]] = 1

        for i in range(len(t)):
            if t[i] in hash_table:
                hash_table[t[i]] -= 1
                if hash_table[t[i]] < 0:
                    return False
            else:
                return False
        return True