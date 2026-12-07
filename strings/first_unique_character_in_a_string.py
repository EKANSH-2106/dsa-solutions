# Problem: First Unique Character in a String
# Link: https://leetcode.com/problems/first-unique-character-in-a-string/
#
# Approach:
#   Two passes. First, build a frequency dictionary (character -> count).
#   Second, walk through the string in its original order and return the
#   position of the first character whose count is exactly 1. If no character
#   appears only once, return -1. The second pass goes over the string (not the
#   dictionary) so the original order is kept.
#
# Time: O(n)
# Space: O(1) for lowercase letters (at most 26 keys), O(k) in general


class Solution:
    def firstUniqChar(self, s: str) -> int:
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for i, ch in enumerate(s):
            if count[ch] == 1:
                return i
        return -1
