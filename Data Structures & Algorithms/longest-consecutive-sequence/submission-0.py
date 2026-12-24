class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        streak = 0

        for num in nums:
            if num - 1 in nums: continue
            curr, next_num = 1, num + 1
            while next_num in nums:
                curr += 1
                next_num += 1
            if curr > streak: streak = curr
        return streak