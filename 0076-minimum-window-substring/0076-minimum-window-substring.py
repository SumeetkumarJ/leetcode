from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count = Counter(t)
        required = len(t)
        left = 0
        start = 0
        min_length = float("inf")

        for right, ch in enumerate(s):
            if count[ch] > 0:
                required -= 1

            count[ch] -= 1

            while required == 0:
                if right - left + 1 < min_length:
                    min_length = right - left + 1
                    start = left

                count[s[left]] += 1

                if count[s[left]] > 0:
                    required += 1

                left += 1

        return "" if min_length == float("inf") else s[start:start + min_length]