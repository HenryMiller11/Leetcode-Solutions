
class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = list(s)

        for i in range(1, len(s), 2):
            x = int(s[i])
            ans[i] = chr(ord(s[i-1]) + x)

        return ''.join(ans)
