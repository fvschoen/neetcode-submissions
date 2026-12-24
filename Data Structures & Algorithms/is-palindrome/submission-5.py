class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s = ''.join(filter(str.isalnum, s.lower()))
        n, i = len(s), 0

        while i < n // 2:
            if s[i] != s[n - i - 1]: return False
            i += 1
        return True