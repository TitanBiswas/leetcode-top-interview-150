"""
135. Candy (Hard)
https://leetcode.com/problems/candy/

Approach: Two passes: left-to-right for rising left neighbours, right-to-left for rising right neighbours, keep the max.
Time: O(n)   Space: O(n)
"""
from typing import List


class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        c = [1] * n
        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                c[i] = c[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                c[i] = max(c[i], c[i + 1] + 1)
        return sum(c)
