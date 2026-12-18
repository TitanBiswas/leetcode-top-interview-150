"""
55. Jump Game (Medium)
https://leetcode.com/problems/jump-game/

Approach: Greedy: track the farthest reachable index; fail if current index passes it.
Time: O(n)   Space: O(1)
"""
from typing import List


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        reach = 0
        for i, n in enumerate(nums):
            if i > reach:
                return False
            reach = max(reach, i + n)
        return True
