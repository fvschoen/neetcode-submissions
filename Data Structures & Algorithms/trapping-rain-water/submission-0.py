class Solution:
    def trap(self, height: List[int]) -> int:
        
        water = [0] * len(height)
        water[0], water[-1] = 0, 0

        prelr = [0] * len(height)
        prerl = [0] * len(height)

        prelr[0] = height[0]
        for i in range(1, len(height), 1):
            prelr[i] = max(prelr[i - 1], height[i])

        prerl[-1] = height[-1]
        for j in range(len(height) - 2, -1, -1):
            prerl[j] = max(prerl[j + 1], height[j])

        for i in range (len(height)):
            water[i] = max(0, min(prelr[i], prerl[i]) - height [i])

        return sum(water)