# Problem: 1047. Remove All Adjacent Duplicates In String
# Link: https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/
# Difficulty: Easy
# Pattern: Stack
# Time: O(n)
# Space: O(n)

class Solution(object):
    def removeDuplicates(self, s):
        stack = []
        for i in s:
            if stack and stack[-1] == i:
                stack.pop()
            else:
                stack.append(i)
        return "".join(stack)