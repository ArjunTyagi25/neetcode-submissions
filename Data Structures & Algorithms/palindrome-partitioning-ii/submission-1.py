class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        isPalindrome = [[False] * n for _ in range(n)]
        for i in range(n):
            for L,R in [(i,i), (i,i+1)]:
                while L >=0 and R < n and s[L] == s[R]:
                    isPalindrome[L][R] = True
                    L -= 1
                    R += 1
            
        memo = {}
        def rec(i):
            if i == n:
                return 0
            if i in memo:
                return memo[i]

            res = float('inf')
            for j in range(i+1, len(s)+1):
                if isPalindrome[i][j-1]:
                    res = min(res, 1 + rec(j))
            memo[i] = res
            
            return res

        return rec(0) - 1
