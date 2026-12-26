# Problem: Minimum Number of Days to Make m Bouquets
# Link: https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/
#
# Approach:
#   Binary search over the day number, between min(bloomDay) and max(bloomDay).
#   The check "can m bouquets be made by day mid?" flips exactly once (too
#   early fails, later days work), so we want the first day that works. To
#   count bouquets by day mid, walk through the flowers keeping a run of
#   adjacent bloomed flowers (bloomDay[i] <= mid): when the run reaches k,
#   count a bouquet and reset the run to 0; an unbloomed flower also resets the
#   run. If bouquets >= m, mid works and could be the smallest, so keep it
#   (right = mid). Otherwise it is too early (left = mid + 1). If m * k is more
#   than the number of flowers, return -1 immediately.
#
# Time: O(n log(max(bloomDay) - min(bloomDay)))
# Space: O(1)


class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        if m * k > len(bloomDay):
            return -1
        left = min(bloomDay)
        right = max(bloomDay)
        while left < right:
            mid = (left + right) // 2
            bouquets = 0
            run = 0
            for d in bloomDay:
                if d <= mid:
                    run += 1
                    if run == k:
                        bouquets += 1
                        run = 0
                else:
                    run = 0
            if bouquets >= m:
                right = mid
            else:
                left = mid + 1
        return left
