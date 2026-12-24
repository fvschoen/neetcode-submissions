class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        n = len(nums)
        res = set()
        visited = {v:k for k,v in enumerate(nums)}

        for i in range(n):
            for j in range(i + 1, n, 1):
                sum2 = -1 * (nums[i] + nums[j])
                if sum2 in visited:
                    k = visited[sum2]

                    if k > j: 
                        tup = tuple(sorted((nums[i], nums[j], nums[k])))
                        res.add(tup)
        if len(res) == 0:
            return []
        return [list(a) for a in res]