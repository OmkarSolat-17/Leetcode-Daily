# Problem: 205. Isomorphic Strings
# Link: https://leetcode.com/problems/isomorphic-strings/
# Difficulty: Easy
# Pattern: Hashing / Bidirectional Mapping
# Time: O(n)
# Space: O(n) in Python 2 due to zip(s,t); O(1) in Python 3 for a fixed alphabet

class Solution(object):
    def isIsomorphic(self, s, t):
        s_to_t = {}
        t_to_s = {}
        for c1, c2 in zip(s,t):
            if c1 in s_to_t:
                if s_to_t[c1] != c2:
                    return False
            s_to_t[c1] = c2

            if c2 in t_to_s:
                if t_to_s[c2] != c1:
                    return False
            t_to_s[c2] = c1

        return True