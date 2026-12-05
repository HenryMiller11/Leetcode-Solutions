
class Solution:
    def resultingString(self, s: str) -> str:
        ans = []

        for ch in s:
            if ans:
                diff = abs(ord(ch) - ord(ans[-1]))

                if diff == 1 or diff == 25:
                    ans.pop()
                    continue

            ans.append(ch)

        return ''.join(ans)
