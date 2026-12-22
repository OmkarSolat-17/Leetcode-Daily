# Problem: 76. Minimum Window Substring
# Link: https://leetcode.com/problems/minimum-window-substring/
# Difficulty: Hard
# Pattern: Sliding Window / Frequency Maps
# Time: O(len(s) + len(t))
# Space: O(1) for the fixed English-letter alphabet, excluding output

class Solution(object):
    def minWindow(self, s, t):
        if len(t) > len(s):
            return ""
        
        required = {}
        for ch in t:
            required[ch] = required.get(ch,0) + 1
        
        window = {}
        formed = 0
        required_count = len(required)
        left = 0
        start = 0
        min_length = float('inf')

        for right in range(len(s)):
            ch = s[right]
            window[ch] = window.get(ch,0) + 1
            
            if ch in required and window[ch] == required[ch]:
                formed += 1

            while formed == required_count:
                if right - left + 1 < min_length:
                    min_length = right - left + 1
                    start = left
                
                left_char = s[left]
                if left_char in required:
                    window[left_char] -= 1
                    if window[left_char] < required[left_char]:
                        formed -= 1
                left += 1

        if min_length == float('inf'):
            return ""
        return s[start:start + min_length]