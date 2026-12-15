# Problem: Sqrt(x)
# Link: https://leetcode.com/problems/sqrtx/
#
# Approach:
#   Binary search over the possible answers 0..x instead of over an array.
#   The check "mid * mid <= x" is true for small candidates and false for
#   large ones, so it flips exactly once. We want the last candidate where it
#   is true. If mid * mid <= x, mid could be the answer, so save it in ans and
#   search the right half for a bigger one (left = mid + 1). Otherwise mid is
#   too big, so search the left half (right = mid - 1).
#
# Time: O(log x)
# Space: O(1)


class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x
        ans = 0
        while left <= right:
            mid = (left + right) // 2
            if mid * mid <= x:
                ans = mid
                left = mid + 1
            else:
                right = mid - 1
        return ans
