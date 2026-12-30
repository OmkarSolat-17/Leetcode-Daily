# Problem: 345. Reverse Vowels of a String
# Link: https://leetcode.com/problems/reverse-vowels-of-a-string/
# Difficulty: Easy
# Pattern: Two Pointers
# Time: O(n)
# Space: O(n)

class Solution(object):
    def reverseVowels(self, s):
        vowels = set('aeiouAEIOU')
        chars = list(s)
        left = 0
        right = len(s) - 1
        while left < right:
            if chars[left] not in vowels:
                left += 1
            elif chars[right] not in vowels:
                right -= 1
            else:
                chars[left], chars[right] = chars[right], chars[left]
                left += 1
                right -= 1
        return "".join(chars)