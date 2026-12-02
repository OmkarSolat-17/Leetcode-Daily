# Problem: 13. Roman to Integer
# Link: https://leetcode.com/problems/roman-to-integer/
# Difficulty: Easy
# Pattern: String Scan / Roman Numeral Conversion
# Time: O(n)
# Space: O(1)
# Runtime: 13 ms (Beats 44.60%) | Memory: 12.22 MB (Beats 37.65%)

class Solution(object):
    def romanToInt(self, s):
        d={'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
        val = 0
        for i in range(len(s)-1):
            if d[s[i]] < d[s[i+1]]:
                val -= d[s[i]]
            else:
                val += d[s[i]]
        val += d[s[-1]]
        return val