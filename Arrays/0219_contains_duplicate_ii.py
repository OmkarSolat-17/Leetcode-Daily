# Problem: 219. Contains Duplicate II
# Link: https://leetcode.com/problems/contains-duplicate-ii/
# Difficulty: Easy
# Pattern: Hashing / Last-Seen Index Map
# Time: O(n) average
# Space: O(n)

class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        last_seen = {}
        for i,num in enumerate(nums):
            if num in last_seen:
                if i - last_seen[num] <= k:
                    return True
            last_seen[num] = i
        return False