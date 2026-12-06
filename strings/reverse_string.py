# Problem: Reverse String
# Link: https://leetcode.com/problems/reverse-string/
#
# Approach:
#   Two pointers. Put one marker at each end of the list, swap the two
#   characters they point to, then move both markers toward the middle. Stop
#   when they meet or cross. The swap is done in place, so no second list is
#   needed.
#
# Time: O(n)
# Space: O(1)


class Solution:
    def reverseString(self, s: list[str]) -> None:
        left = 0
        right = len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
