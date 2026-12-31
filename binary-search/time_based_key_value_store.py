# Problem: Time Based Key-Value Store
# Link: https://leetcode.com/problems/time-based-key-value-store/
#
# Approach:
#   Keep a dictionary mapping each key to a list of (timestamp, value) pairs.
#   Timestamps for the same key only increase, so appending in set keeps each
#   list sorted by time. In get, binary search the key's list for the last pair
#   whose timestamp is at most the requested one: if pairs[mid]'s time is
#   <= timestamp, save its value in ans and keep searching to the right for a
#   later qualifying pair (left = mid + 1); otherwise it is too late, so search
#   the left side (right = mid - 1). If no pair qualifies, ans stays "".
#
# Time: set O(1), get O(log n) where n = entries for that key
# Space: O(total number of set calls)


class TimeMap:
    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        pairs = self.store[key]
        left = 0
        right = len(pairs) - 1
        ans = ""
        while left <= right:
            mid = (left + right) // 2
            if pairs[mid][0] <= timestamp:
                ans = pairs[mid][1]
                left = mid + 1
            else:
                right = mid - 1
        return ans
