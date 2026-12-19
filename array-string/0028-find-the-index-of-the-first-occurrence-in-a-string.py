"""
28. Find the Index of the First Occurrence in a String (Easy)
https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/

Approach: Slide a window of len(needle) over haystack and return the first start index where the window equals needle.
Time: O(n * m)   Space: O(m) for the slice
"""


class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n, m = len(haystack), len(needle)
        for i in range(n - m + 1):
            if haystack[i:i + m] == needle:
                return i
        return -1
