
class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        curr = 0
        ans = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')

            curr += i - last[idx]
            ans += curr

            last[idx] = i

        return ans
