"""
42. Trapping Rain Water (Hard)
https://leetcode.com/problems/trapping-rain-water/

Approach: Two pointers: move the lower side inward; water at a bar = max wall seen on that side minus its height.
Time: O(n)   Space: O(1)
"""
from typing import List


class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        lmax = rmax = water = 0
        while l < r:
            if height[l] < height[r]:
                lmax = max(lmax, height[l])
                water += lmax - height[l]
                l += 1
            else:
                rmax = max(rmax, height[r])
                water += rmax - height[r]
                r -= 1
        return water
