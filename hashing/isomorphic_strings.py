# Problem: Isomorphic Strings
# Link: https://leetcode.com/problems/isomorphic-strings/
#
# Approach:
#   Use two dictionaries, one for each direction: s_to_t (the letter of t
#   each letter of s maps to) and t_to_s (the letter of s each letter of t
#   came from). Go through both strings together with zip. For each pair (a, b):
#   if a already maps to something other than b, or b already came from
#   something other than a, the mapping conflicts, so return False. Otherwise
#   record the pair in both dictionaries. The second dictionary is what stops
#   two different letters from mapping to the same letter.
#
# Time: O(n)
# Space: O(k)  (k = number of distinct characters, at most the alphabet size)


class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        s_to_t = {}
        t_to_s = {}
        for a, b in zip(s, t):
            if a in s_to_t and s_to_t[a] != b:
                return False
            if b in t_to_s and t_to_s[b] != a:
                return False
            s_to_t[a] = b
            t_to_s[b] = a
        return True
