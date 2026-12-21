class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        from functools import lru_cache

        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):

            if i == n and j == m:
                return diff == 0

            # Read numbers from s1
            num = 0
            for x in range(i, min(i + 3, n)):
                if not s1[x].isdigit():
                    break

                num = num * 10 + int(s1[x])

                if dfs(x + 1, j, diff + num):
                    return True

            # Read numbers from s2
            num = 0
            for x in range(j, min(j + 3, m)):
                if not s2[x].isdigit():
                    break

                num = num * 10 + int(s2[x])

                if dfs(i, x + 1, diff - num):
                    return True

            # s1 has extra unmatched characters
            if diff > 0:
                if j < m and s2[j].isalpha():
                    return dfs(i, j + 1, diff - 1)

            # s2 has extra unmatched characters
            elif diff < 0:
                if i < n and s1[i].isalpha():
                    return dfs(i + 1, j, diff + 1)

            # Both sides are balanced
            else:
                if i < n and j < m:
                    if s1[i].isalpha() and s2[j].isalpha():
                        if s1[i] == s2[j]:
                            return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)