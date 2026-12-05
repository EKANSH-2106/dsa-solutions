# Problem: Is Subsequence
# Link: https://leetcode.com/problems/is-subsequence/
#
# Approach:
#   Two pointers. Keep a marker i on the character of s that we are still
#   looking for. Walk through t one character at a time, and whenever the
#   current character of t matches s[i], move i forward. If i reaches len(s)
#   at the end, every character of s was found in order, so s is a
#   subsequence of t. An empty s always returns True.
#
# Time: O(n)  (n = length of t)
# Space: O(1)


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0
        for ch in t:
            if i < len(s) and ch == s[i]:
                i += 1
        return i == len(s)
