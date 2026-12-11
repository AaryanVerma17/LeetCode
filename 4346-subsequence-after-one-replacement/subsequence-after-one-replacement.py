class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        if n == 0:
            return True
        suf = [-1] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1
        if suf[0] != -1:
            return True
        cur = -1
        for i in range(n):
            if suf[i + 1] > cur + 1:
                return True
            cur += 1
            while cur < m and t[cur] != s[i]:
                cur += 1
            if cur >= m:
                break
        return False