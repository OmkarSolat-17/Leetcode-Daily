# Problem: 3894. Traffic Signal Color
# Link: https://leetcode.com/problems/traffic-signal-color/
# Difficulty: Easy
# Pattern: Simulation / Conditional Checks
# Time: O(1)
# Space: O(1)

class Solution(object):
    def trafficSignal(self, timer):
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"    
        return "Invalid"