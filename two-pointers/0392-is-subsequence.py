"""
392. Is Subsequence (Easy)
https://leetcode.com/problems/is-subsequence/

Approach: Walk t once, advancing a pointer in s whenever the characters match; s is a subsequence if the pointer reaches its end.
Time: O(len(t))   Space: O(1)
"""


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0
        for ch in t:
            if i < len(s) and s[i] == ch:
                i += 1
        return i == len(s)
