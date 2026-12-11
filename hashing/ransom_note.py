# Problem: Ransom Note
# Link: https://leetcode.com/problems/ransom-note/
#
# Approach:
#   Build a frequency dictionary (letter -> count) of the magazine. Then go
#   through the ransom note one letter at a time. If the count of that letter
#   is 0 (including letters that never appear in the magazine, via
#   count.get(ch, 0)), the note can't be built, so return False. Otherwise use
#   up one copy by subtracting 1 from its count. If every letter of the note
#   was available, return True.
#
# Time: O(m + n)  (m = magazine length, n = note length)
# Space: O(1) for lowercase letters (at most 26 keys), O(k) in general


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        count = {}
        for ch in magazine:
            count[ch] = count.get(ch, 0) + 1
        for ch in ransomNote:
            if count.get(ch, 0) == 0:
                return False
            count[ch] -= 1
        return True
