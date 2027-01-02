# Problem: Kth Smallest Element in a Sorted Matrix
# Link: https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/
#
# Approach:
#   Binary search over the values between matrix[0][0] (smallest) and
#   matrix[n-1][n-1] (largest). For a candidate value mid, count how many
#   elements are <= mid by walking from the bottom-left corner: if the current
#   element is <= mid, everything above it in that column is too, so add
#   row + 1 to the count and move one column right; otherwise move one row up.
#   If the count is >= k, the kth smallest is mid or smaller, so keep mid
#   (right = mid). Otherwise it is bigger (left = mid + 1). Loop while
#   left < right; left ends on the kth smallest value.
#
# Time: O(n * log(max - min))
# Space: O(1)


class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        n = len(matrix)
        left = matrix[0][0]
        right = matrix[n - 1][n - 1]
        while left < right:
            mid = (left + right) // 2
            count = 0
            row = n - 1
            col = 0
            while row >= 0 and col < n:
                if matrix[row][col] <= mid:
                    count += row + 1
                    col += 1
                else:
                    row -= 1
            if count >= k:
                right = mid
            else:
                left = mid + 1
        return left
