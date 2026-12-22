class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        def rec(current_step):
            if current_step == n:
                return 1
            if current_step > n:
                return 0

            if current_step in memo:
                return memo[current_step]

            res = rec(current_step + 1) + rec(current_step + 2)
            memo[current_step] = res
            return res
        return rec(0)
        