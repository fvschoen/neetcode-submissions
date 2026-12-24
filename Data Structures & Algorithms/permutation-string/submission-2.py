class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False

        cnt1 = Counter(s1)
        n, m = len(s1), len(s2)

        cnt2 = Counter(s2[0:n])
        if cnt1 == cnt2: return True

        for i in range(1, m - n + 1, 1):

            cnt2[s2[i-1]] -= 1
            if cnt2[s2[i-1]] == 0:
                del cnt2[s2[i-1]]

            if s2[i+n - 1] in cnt2:
                cnt2[s2[i+n - 1]] += 1
            else:
                cnt2[s2[i+n - 1]] = 1
            if cnt1 == cnt2: return True

        return False