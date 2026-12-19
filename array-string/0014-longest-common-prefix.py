"""
14. Longest Common Prefix (Easy)
https://leetcode.com/problems/longest-common-prefix/

Approach: Vertical scan: walk the shortest string's characters and stop at the first index where any string differs.
Time: O(S) where S is the total number of characters   Space: O(1)
"""
from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        shortest = min(strs, key=len)
        for i, ch in enumerate(shortest):
            for s in strs:
                if s[i] != ch:
                    return shortest[:i]
        return shortest
