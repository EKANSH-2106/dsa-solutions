# Problem: First Bad Version
# Link: https://leetcode.com/problems/first-bad-version/
#
# Approach:
#   The versions are "sorted" by the check isBadVersion: all good versions come
#   first, then all bad ones. Binary search for the point where it flips. Look
#   at the middle version: if it is bad, the first bad version is mid or
#   earlier, so keep mid in the range (right = mid). If it is not bad, the first
#   bad version is after it (left = mid + 1). Loop while left < right; when the
#   markers meet, left is the first bad version.
#
# Time: O(log n)
# Space: O(1)


# The isBadVersion API is already defined by LeetCode.
# def isBadVersion(version: int) -> bool:


class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n
        while left < right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left
