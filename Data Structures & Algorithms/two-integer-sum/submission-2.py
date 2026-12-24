class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_diff = [target - v for v in nums]
        print (nums_diff)
        for i, n1 in enumerate(nums_diff):
            if n1 in nums:
                if i == nums.index(n1): continue
                return sorted([i, nums.index(n1)])