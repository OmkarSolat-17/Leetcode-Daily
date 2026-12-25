# Problem: 1732. Find the Highest Altitude
# Link: https://leetcode.com/problems/find-the-highest-altitude/
# Difficulty: Easy
# Pattern: Prefix Sum / Running Maximum
# Time: O(n)
# Space: O(1)

class Solution(object):
    def largestAltitude(self, gain):
        max_altitude = 0
        prefix_sum = 0
        for g in gain:
            prefix_sum += g
            if prefix_sum > max_altitude:
                max_altitude = prefix_sum
        return max_altitude