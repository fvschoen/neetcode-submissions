class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0

        l, n = 0, len(s)
        seen = set()

        for r, ch in enumerate(s):
            while ch in seen:
                seen.remove(s[l])
                l += 1
            seen.add(ch)
            max_len = max(max_len, r - l + 1)

        return max_len
            