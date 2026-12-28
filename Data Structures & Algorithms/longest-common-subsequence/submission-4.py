class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = []
        m = len(text1)
        n = len(text2)

        for r in range(m+1):
            row = []
            for c in range(n+1):
                row.append(0)
            dp.append(row)

        for c in range(n-1, -1, -1):
            for r in range(m-1, -1, -1):
                if text1[r] == text2[c]:
                    dp[r][c] = 1 + dp[r+1][c+1]
                else:
                    dp[r][c] = max(dp[r+1][c], dp[r][c+1])

        return dp[0][0]