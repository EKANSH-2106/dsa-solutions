# Problem: Capacity To Ship Packages Within D Days
# Link: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/
#
# Approach:
#   Binary search over the ship's capacity, not over an array. The smallest
#   possible capacity is max(weights) (it must carry the heaviest package) and
#   the largest useful one is sum(weights) (everything in one day). The check
#   "can the ship finish within days days at this capacity?" flips exactly
#   once, so we want the first capacity that works. To count the days a
#   capacity mid needs, go through the packages in order keeping today's load:
#   if the next package would push the load over mid, start a new day
#   (needed += 1, load = 0), then add the package. If needed <= days, mid
#   works and could be the smallest, so keep it (right = mid). Otherwise it is
#   too small (left = mid + 1). Loop while left < right; return left.
#
# Time: O(n log(sum(weights) - max(weights)))
# Space: O(1)


class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)
        while left < right:
            mid = (left + right) // 2
            needed = 1
            load = 0
            for w in weights:
                if load + w > mid:
                    needed += 1
                    load = 0
                load += w
            if needed <= days:
                right = mid
            else:
                left = mid + 1
        return left
