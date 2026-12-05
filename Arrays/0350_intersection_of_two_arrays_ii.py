# Problem: 350. Intersection of Two Arrays II
# Link: https://leetcode.com/problems/intersection-of-two-arrays-ii/
# Difficulty: Easy
# Pattern: Hashing / Frequency Map
# Time: O(n + m) average
# Space: O(min(n, m))

class Solution(object):
    def intersect(self, nums1, nums2):
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        d = dict()
        l = list()
        for i in nums1:
            if i not in d:
                d[i] = 1
            else:
                d[i] += 1
        for i in nums2:
            if i in d:
                d[i] -= 1
                l.append(i)
                if d[i] == 0:
                    d.pop(i)
        return l
