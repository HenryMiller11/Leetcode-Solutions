from typing import List
from collections import deque

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        P = [0] * (n + 1)
        C = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        INF = 10**30

        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for t in range(1, n + 1):
            q = deque()
            curr = [INF] * (n + 1)

            for i in range(t, n + 1):
                j = i - 1

                if prev[j] < INF:
                    m = -C[j]
                    b = prev[j]

                    while len(q) >= 2:
                        m1, b1 = q[-2]
                        m2, b2 = q[-1]

                        if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                            q.pop()
                        else:
                            break

                    q.append((m, b))

                x = P[i] + k * t

                while len(q) >= 2:
                    if q[0][0] * x + q[0][1] >= q[1][0] * x + q[1][1]:
                        q.popleft()
                    else:
                        break

                if q:
                    curr[i] = x * C[i] + q[0][0] * x + q[0][1]

            ans = min(ans, curr[n])
            prev = curr

        return ans