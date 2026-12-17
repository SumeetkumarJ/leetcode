from functools import lru_cache

class Solution:
    def isScramble(self, s1: str, s2: str) -> bool:
        @lru_cache(None)
        def dfs(i, j, length):
            a = s1[i:i + length]
            b = s2[j:j + length]

            if a == b:
                return True

            if sorted(a) != sorted(b):
                return False

            for k in range(1, length):
                if dfs(i, j, k) and dfs(i + k, j + k, length - k):
                    return True

                if dfs(i, j + length - k, k) and dfs(i + k, j, length - k):
                    return True

            return False

        return dfs(0, 0, len(s1))