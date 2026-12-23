class Solution:
    def climbStairs(self, n: int) -> int:
        a = 1
        b = 0
        res = 0

        for i in range(n-1, -1, -1):
            res = a + b
            a, b = res, a

        return res
        