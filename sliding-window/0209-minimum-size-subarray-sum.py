"""
209. Minimum Size Subarray Sum (Medium)
https://leetcode.com/problems/minimum-size-subarray-sum/

Approach: Grow a window to the right; while its sum reaches the target, record the length and shrink from the left. All numbers are positive, so shrinking only lowers the sum.
Time: O(n)   Space: O(1)
"""
from typing import List


class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        total = 0
        best = float('inf')
        for right, x in enumerate(nums):
            total += x
            while total >= target:
                best = min(best, right - left + 1)
                total -= nums[left]
                left += 1
        return 0 if best == float('inf') else best
