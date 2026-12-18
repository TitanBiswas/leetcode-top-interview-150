"""
238. Product of Array Except Self (Medium)
https://leetcode.com/problems/product-of-array-except-self/

Approach: Prefix products left to right, then multiply by suffix products right to left. No division.
Time: O(n)   Space: O(1) extra (output excluded)
"""
from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n
        p = 1
        for i in range(n):
            res[i] = p
            p *= nums[i]
        s = 1
        for i in range(n - 1, -1, -1):
            res[i] *= s
            s *= nums[i]
        return res
