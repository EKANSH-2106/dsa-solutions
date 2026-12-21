# Problem: Search a 2D Matrix
# Link: https://leetcode.com/problems/search-a-2d-matrix/
#
# Approach:
#   Each row continues where the row above ended, so reading the matrix row by
#   row gives one long sorted list of rows * cols numbers. Run a normal binary
#   search on the positions 0..rows * cols - 1 without building the list. To
#   read the value at position mid, convert it to a (row, column) pair:
#   row = mid // cols and column = mid % cols. If the value equals the target
#   return True; if it is smaller move left up (left = mid + 1); otherwise move
#   right down (right = mid - 1). If the loop ends, return False.
#
# Time: O(log(m * n))
# Space: O(1)


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        left = 0
        right = rows * cols - 1
        while left <= right:
            mid = (left + right) // 2
            value = matrix[mid // cols][mid % cols]
            if value == target:
                return True
            elif value < target:
                left = mid + 1
            else:
                right = mid - 1
        return False
