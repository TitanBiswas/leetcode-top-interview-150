"""
11. Container With Most Water (Medium)
https://leetcode.com/problems/container-with-most-water/

Approach: Two pointers at both ends; record the area, then move the shorter wall inward since only that can lead to a larger area.
Time: O(n)   Space: O(1)
"""
from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        best = 0
        while l < r:
            best = max(best, (r - l) * min(height[l], height[r]))
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return best
