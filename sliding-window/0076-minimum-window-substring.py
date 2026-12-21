"""
76. Minimum Window Substring (Hard)
https://leetcode.com/problems/minimum-window-substring/

Approach: Count what t still needs. Expand right until nothing is missing, then drop extra characters from the left, record the window, and give up one needed character to keep searching.
Time: O(len(s) + len(t))   Space: O(alphabet)
"""
from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        missing = len(t)
        left = 0
        start, end = 0, 0
        for right, ch in enumerate(s, 1):
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1
            if missing == 0:
                while need[s[left]] < 0:
                    need[s[left]] += 1
                    left += 1
                if end == 0 or right - left < end - start:
                    start, end = left, right
                need[s[left]] += 1
                missing += 1
                left += 1
        return s[start:end]
