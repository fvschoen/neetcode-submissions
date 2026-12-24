class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False

        cnt1 = Counter(s1)
        n, m = len(s1), len(s2)

        for i in range(m - n + 1):
            if Counter(s2[i:(i + n)]) == cnt1:
                return True
        return False