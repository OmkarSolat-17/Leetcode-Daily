# Problem: 20. Valid Parentheses
# Link: https://leetcode.com/problems/valid-parentheses/
# Difficulty: Easy
# Pattern: Stack
# Time: O(n)
# Space: O(n)

class Solution(object):
    def isValid(self, s):
        if len(s)%2 != 0:
            return False
            
        dic1 = {'}':'{',')':'(',']':'['}
        seen = []
        for i in s:
            if i not in dic1:
                seen.append(i)
            else:
                if not seen or seen[-1] != dic1[i]:
                    return False
                seen.pop()
        return len(seen)==0