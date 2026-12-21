# LeetCode Top Interview 150

My Python 3 solutions to LeetCode's [Top Interview 150](https://leetcode.com/studyplan/top-interview-150/) study plan. Each file has the problem link, the approach, and time/space complexity. Every solution here was accepted on LeetCode.

Profile: [leetcode.com/u/TitanBiswas](https://leetcode.com/u/TitanBiswas/)

## Progress

**38 / 150** solved

## Array / String

| # | Problem | Difficulty | Solution | Time | Space |
|---|---|---|---|---|---|
| 55 | [Jump Game](https://leetcode.com/problems/jump-game/) | Medium | [Python](array-string/0055-jump-game.py) | O(n) | O(1) |
| 45 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium | [Python](array-string/0045-jump-game-ii.py) | O(n) | O(1) |
| 274 | [H-Index](https://leetcode.com/problems/h-index/) | Medium | [Python](array-string/0274-h-index.py) | O(n log n) | O(1) |
| 380 | [Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | Medium | [Python](array-string/0380-insert-delete-getrandom-o1.py) | O(1) average per op | O(n) |
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | [Python](array-string/0238-product-of-array-except-self.py) | O(n) | O(1) extra (output excluded) |
| 134 | [Gas Station](https://leetcode.com/problems/gas-station/) | Medium | [Python](array-string/0134-gas-station.py) | O(n) | O(1) |
| 135 | [Candy](https://leetcode.com/problems/candy/) | Hard | [Python](array-string/0135-candy.py) | O(n) | O(n) |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard | [Python](array-string/0042-trapping-rain-water.py) | O(n) | O(1) |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | [Python](array-string/0013-roman-to-integer.py) | O(n) | O(1) |
| 12 | [Integer to Roman](https://leetcode.com/problems/integer-to-roman/) | Medium | [Python](array-string/0012-integer-to-roman.py) | O(1) | O(1) |
| 58 | [Length of Last Word](https://leetcode.com/problems/length-of-last-word/) | Easy | [Python](array-string/0058-length-of-last-word.py) | O(n) | O(1) |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | [Python](array-string/0014-longest-common-prefix.py) | O(S) | O(1) |
| 151 | [Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/) | Medium | [Python](array-string/0151-reverse-words-in-a-string.py) | O(n) | O(n) |
| 6 | [Zigzag Conversion](https://leetcode.com/problems/zigzag-conversion/) | Medium | [Python](array-string/0006-zigzag-conversion.py) | O(n) | O(n) |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | [Python](array-string/0028-find-the-index-of-the-first-occurrence-in-a-string.py) | O(n * m) | O(m) |
| 68 | [Text Justification](https://leetcode.com/problems/text-justification/) | Hard | [Python](array-string/0068-text-justification.py) | O(total characters) | O(maxWidth) per line |

## Two Pointers

| # | Problem | Difficulty | Solution | Time | Space |
|---|---|---|---|---|---|
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | [Python](two-pointers/0125-valid-palindrome.py) | O(n) | O(1) |
| 392 | [Is Subsequence](https://leetcode.com/problems/is-subsequence/) | Easy | [Python](two-pointers/0392-is-subsequence.py) | O(len(t)) | O(1) |
| 167 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | [Python](two-pointers/0167-two-sum-ii-input-array-is-sorted.py) | O(n) | O(1) |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | [Python](two-pointers/0011-container-with-most-water.py) | O(n) | O(1) |
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | Medium | [Python](two-pointers/0015-3sum.py) | O(n^2) | O(1) extra (output excluded) |

## Sliding Window

| # | Problem | Difficulty | Solution | Time | Space |
|---|---|---|---|---|---|
| 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | [Python](sliding-window/0209-minimum-size-subarray-sum.py) | O(n) | O(1) |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | [Python](sliding-window/0003-longest-substring-without-repeating-characters.py) | O(n) | O(min(n, alphabet)) |
| 30 | [Substring with Concatenation of All Words](https://leetcode.com/problems/substring-with-concatenation-of-all-words/) | Hard | [Python](sliding-window/0030-substring-with-concatenation-of-all-words.py) | O(n * wordLength) | O(number of words) |
| 76 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | [Python](sliding-window/0076-minimum-window-substring.py) | O(len(s) + len(t)) | O(alphabet) |

## Matrix

| # | Problem | Difficulty | Solution | Time | Space |
|---|---|---|---|---|---|
| 36 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | [Python](matrix/0036-valid-sudoku.py) | O(81) = O(1) | O(81) = O(1) |
| 54 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium | [Python](matrix/0054-spiral-matrix.py) | O(m * n) | O(1) extra (output excluded) |
| 48 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | [Python](matrix/0048-rotate-image.py) | O(n^2) | O(1) |
| 73 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | Medium | [Python](matrix/0073-set-matrix-zeroes.py) | O(m * n) | O(1) |
| 289 | [Game of Life](https://leetcode.com/problems/game-of-life/) | Medium | [Python](matrix/0289-game-of-life.py) | O(m * n) | O(1) |
