# Problem: 3842. Toggle Light Bulbs
# Link: https://leetcode.com/problems/toggle-light-bulbs/
# Difficulty: Easy
# Pattern: Hashing / Set Simulation
# Time: O(n) average with bulb numbers restricted to 1..100
# Space: O(1) with at most 100 bulb numbers

class Solution(object):
    def toggleLightBulbs(self, bulbs):
        on = set()
        for b in bulbs:
            if b in on:
                on.remove(b)
            else:
                on.add(b)
        return sorted(on)