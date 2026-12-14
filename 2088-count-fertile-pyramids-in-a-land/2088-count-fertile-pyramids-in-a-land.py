
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def count(grid):
            dp = [row[:] for row in grid]
            ans = 0

            for i in range(1, m):
                for j in range(1, n - 1):
                    if dp[i][j] == 1:
                        dp[i][j] = 1 + min(
                            dp[i - 1][j - 1],
                            dp[i - 1][j],
                            dp[i - 1][j + 1]
                        )

                        ans += dp[i][j] - 1

            return ans

        return count(grid) + count(grid[::-1])
