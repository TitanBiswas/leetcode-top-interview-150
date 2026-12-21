"""
30. Substring with Concatenation of All Words (Hard)
https://leetcode.com/problems/substring-with-concatenation-of-all-words/

Approach: All words have the same length, so run one sliding window per starting offset, stepping a whole word at a time. Count words in the window, shrink when a word is over-used, reset on an unknown word, and record the start when the window holds exactly all words.
Time: O(n * wordLength)   Space: O(number of words)
"""
from collections import Counter, defaultdict
from typing import List


class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not s or not words:
            return []
        wl = len(words[0])
        k = len(words)
        need = Counter(words)
        res = []
        n = len(s)
        for offset in range(wl):
            left = offset
            count = 0
            seen = defaultdict(int)
            for right in range(offset, n - wl + 1, wl):
                w = s[right:right + wl]
                if w in need:
                    seen[w] += 1
                    count += 1
                    while seen[w] > need[w]:
                        lw = s[left:left + wl]
                        seen[lw] -= 1
                        count -= 1
                        left += wl
                    if count == k:
                        res.append(left)
                        lw = s[left:left + wl]
                        seen[lw] -= 1
                        count -= 1
                        left += wl
                else:
                    seen.clear()
                    count = 0
                    left = right + wl
        return res
