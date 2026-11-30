# Problem: 88. Merge Sorted Array
# Link: https://leetcode.com/problems/merge-sorted-array/
# Difficulty: Easy
# Pattern: Two Pointers (Backward Merge)
# Time: O(m + n)
# Space: O(1)
# Runtime: 0 ms (Beats 100%) | Memory: 12.08 MB (Beats 86.03%)

class Solution(object):
    def merge(self, nums1, m, nums2, n):
        a = m - 1
        b = n - 1
        c = m + n - 1
        while a >= 0 and b >= 0:
            if nums1[a] > nums2[b]:
                nums1[c] = nums1[a]
                a-=1
            else:
                nums1[c] = nums2[b]
                b-=1
            c-=1
            
        while b >= 0:
            nums1[c] = nums2[b]
            b-=1
            c-=1