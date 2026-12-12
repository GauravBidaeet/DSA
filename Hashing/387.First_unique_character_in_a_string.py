# https://leetcode.com/problems/first-unique-character-in-a-string/description/

class Solution:
    def firstUniqChar(self, s: str) -> int:
        count_table = {}
        for i in range(len(s)):
            if s[i] not in count_table:
                count_table[s[i]] = 1
            else:
                count_table[s[i]] += 1
        for i in range(len(s)):
            if count_table[s[i]] == 1:
                return i
        return -1