# Problem: 58. Length of Last Word
# Link: https://leetcode.com/problems/length-of-last-word/
# Difficulty: Easy
# Pattern: Reverse String Scan
# Time: O(n)
# Space: O(1)

class Solution(object):
    def lengthOfLastWord(self, s):
        length = 0
        for char in reversed(s):
            if char == " ":
                if length == 0:
                    continue
                return length
            length += 1
        return length