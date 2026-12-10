# Problem: Word Pattern
# Link: https://leetcode.com/problems/word-pattern/
#
# Approach:
#   Same idea as Isomorphic Strings, with words in place of the second string.
#   Split s into a list of words. If the number of words differs from the
#   length of the pattern, return False (zip would silently stop at the
#   shorter one). Use two dictionaries: p_to_w (the word each pattern letter
#   maps to) and w_to_p (the pattern letter each word came from). For each
#   pair (p, w), if p already maps to a different word, or w already came from
#   a different letter, the mapping conflicts, so return False. Otherwise
#   record the pair in both dictionaries.
#
# Time: O(n)  (n = number of words)
# Space: O(n)


class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        if len(pattern) != len(words):
            return False
        p_to_w = {}
        w_to_p = {}
        for p, w in zip(pattern, words):
            if p in p_to_w and p_to_w[p] != w:
                return False
            if w in w_to_p and w_to_p[w] != p:
                return False
            p_to_w[p] = w
            w_to_p[w] = p
        return True
