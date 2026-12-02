# Problem: 349. Intersection of Two Arrays
# Link: https://leetcode.com/problems/intersection-of-two-arrays/
# Difficulty: Easy
# Pattern: Hashing / Hash Sets
# Time: O(n + m) average
# Space: O(n + m)
# Runtime: 0 ms (Beats 100.00%) | Memory: 12.16 MB (Beats 88.74%)

class Solution(object):
    def intersection(self, nums1, nums2):
        l = []
        set1 = set(nums1)
        set2 = set(nums2)
        for i in set1:
            if i in set2:
                l.append(i)
        return l