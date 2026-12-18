"""
45. Jump Game II (Medium)
https://leetcode.com/problems/jump-game-ii/

Approach: Greedy BFS by levels: when reaching the end of the current jump range, take a jump to the farthest point seen.
Time: O(n)   Space: O(1)
"""
from typing import List


class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = end = far = 0
        for i in range(len(nums) - 1):
            far = max(far, i + nums[i])
            if i == end:
                jumps += 1
                end = far
        return jumps
