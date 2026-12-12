
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        n = len(nums)
        limit = 10**5

        # Maximum product using two original elements
        a = sorted(nums, key=abs, reverse=True)

        ans = limit * abs(a[0] * a[1])

        # If n >= 4, we can replace an unused element
        # and select three original elements.
        if n >= 4:
            ans = max(
                ans,
                nums[-1] * nums[-2] * nums[-3],
                nums[0] * nums[1] * nums[-1]
            )

        return ans
