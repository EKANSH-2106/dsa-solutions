# Problem: Plus One
# Link: https://leetcode.com/problems/plus-one/
#
# Approach:
#   Add 1 the way you do on paper, starting from the last digit. If a digit is
#   less than 9, add 1 to it and return (no carry needed). If it is 9, it
#   becomes 0 and the carry moves to the digit on its left. If the loop
#   finishes, every digit was 9 (now all 0), so put a new 1 at the front.
#
# Time: O(n)
# Space: O(1) extra (O(n) only when all digits are 9)


class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits
