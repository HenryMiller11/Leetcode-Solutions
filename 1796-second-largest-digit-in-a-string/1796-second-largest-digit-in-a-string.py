class Solution:
    def secondHighest(self, s: str) -> int:
        num = set()
        for ch in s:
            if ch in '1234567890':
                num.add(int(ch))

        res = sorted(list(num),reverse = True)

        if len(res) > 1:
            return res[1]
        else:
            return -1
