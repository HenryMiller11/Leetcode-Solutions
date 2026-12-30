class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for ch in arr:
            if ch not in freq:
                freq[ch] = 1
            else:
                freq[ch] += 1

        for n,c in freq.items():
            if c == 1:
                k -= 1
                if k == 0:
                    return n

        return ""