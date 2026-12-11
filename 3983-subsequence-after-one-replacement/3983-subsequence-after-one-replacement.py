class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        if n > m:
            return False

        left = [-1] * n
        right = [-1] * n

        # Match from left to right
        j = 0
        for i in range(m):
            if j < n and s[j] == t[i]:
                left[j] = i
                j += 1

        if j == n:
            return True

        # Match from right to left
        j = n - 1
        for i in range(m - 1, -1, -1):
            if j >= 0 and s[j] == t[i]:
                right[j] = i
                j -= 1

        # Try replacing one character
        for k in range(n):
            before = left[k - 1] if k > 0 else -1
            after = right[k + 1] if k < n - 1 else m

            if k > 0 and before == -1:
                continue

            if k < n - 1 and after == -1:
                continue

            if before + 1 < after:
                return True

        return False