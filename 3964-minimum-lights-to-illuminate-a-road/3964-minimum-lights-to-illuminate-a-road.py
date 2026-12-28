class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Calculate coverage of existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        active = 0
        covered_until = -1

        for i in range(n):
            active += diff[i]

            # Position is already illuminated
            if active > 0 or i <= covered_until:
                continue

            # Install an additional bulb at i + 1
            ans += 1
            covered_until = min(n - 1, i + 2)

        return ans