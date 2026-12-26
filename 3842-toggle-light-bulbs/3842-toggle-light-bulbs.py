class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = {}
        for i in range(len(bulbs)):
            if bulbs[i] not in freq:
                freq[bulbs[i]] = 1
            else:
                freq[bulbs[i]] += 1

        ans = []
        for n,c in freq.items():
            if c % 2 == 1:
                ans.append(n)

        ans1 = sorted(ans)
        return ans1
