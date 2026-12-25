class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        total = sum(stones)
        memo = {}

        def rec(i, cap):
            if i == len(stones):
                return 0
            if (i, cap) in memo:
                return memo[(i, cap)]

            res = rec(i+1, cap)
            if stones[i] <= cap:
                res = max(res, stones[i] + rec(i+1, cap - stones[i]))
            memo[(i, cap)] = res
            return res

        return abs(total - 2 * rec(0, total//2))