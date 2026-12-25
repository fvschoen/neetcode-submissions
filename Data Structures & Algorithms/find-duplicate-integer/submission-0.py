class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        # fast, slow pointers
        # if cycle exists, they must meet
        sptr, fptr = 0, 0
        while True:
            sptr, fptr = nums[sptr], nums[nums[fptr]]
            if fptr == sptr: break

        # start a new slow pointer, 
        # at zero
        # slow step each
        fptr = 0
        while fptr != sptr:
            sptr, fptr = nums[sptr], nums[fptr]

        # they meet at loop entry
        return sptr