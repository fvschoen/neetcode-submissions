class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        preprod = [1] * n
        postprod = [1] * n
        result = [1] * n

        for i in range(1, n):
            preprod[i] = preprod[i - 1] * nums[i - 1]

        for i in range(n - 2, -1, -1):
            postprod[i] = postprod[i + 1] * nums[i + 1]

        for i in range(n):
            result[i] = preprod[i] * postprod[i]

        return result