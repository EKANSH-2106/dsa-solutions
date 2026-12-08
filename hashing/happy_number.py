# Problem: Happy Number
# Link: https://leetcode.com/problems/happy-number/
#
# Approach:
#   Repeatedly replace n with the sum of the squares of its digits. If it
#   reaches 1, the number is happy. If it never reaches 1, the sequence ends up
#   in a loop, so some number repeats. Keep a set of the numbers already seen:
#   if the current number is already in the set, a loop has started and the
#   number is not happy. Stop when n is 1 or a repeat is found.
#
# Time: O(log n) per step for the digit work; the sequence quickly becomes
#       small, so the number of steps is small in practice
# Space: O(1) in practice (the set stays tiny)


class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            total = 0
            for digit in str(n):
                total += int(digit) ** 2
            n = total
        return n == 1
