from collections import Counter
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        freqs = [[] for _ in range(len(nums) + 1)]
        
        for val, count in counts.items():
            freqs[count].append(val)
            
        top = []
        for freq in range(len(freqs) - 1, 0, -1):
            for val in freqs[freq]:
                top.append(val)
                if len(top) == k:
                    return top
