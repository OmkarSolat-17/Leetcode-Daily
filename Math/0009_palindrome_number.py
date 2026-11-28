# Problem: 9. Palindrome Number
# Link: https://leetcode.com/problems/palindrome-number/
# Difficulty: Easy
# Pattern: Math / Digit Reversal
# Time: O(log x) for positive x
# Space: O(1)
# Runtime: 20ms (Beats 33.70%) | Memory: 12.08MB (Beats 82.43%)

class Solution(object):
    def isPalindrome(self, x):
        if x < 0:
            return False
        temp = x
        rev = 0
        while temp > 0:
            rev = rev * 10 + temp % 10
            temp //= 10
        return x == rev