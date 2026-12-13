# Problem: 1844. Replace All Digits with Characters
# Link: https://leetcode.com/problems/replace-all-digits-with-characters/
# Difficulty: Easy
# Pattern: String Simulation / Character Shifting
# Time: O(n)
# Space: O(n)

class Solution(object):
    def replaceDigits(self, s):
        chars = list(s)
        for i in range(1, len(chars), 2):
            chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))
        return "".join(chars)