class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        total = sum(stones)
        memo = {}

        def rec(i, cap):
            if i == len(stones):
                return 0
            if stones[i] > cap:
                return 0

            if (i, cap) in memo:
                return memo[(i, cap)]

            res = max(stones[i] + rec(i+1, cap - stones[i]), rec(i+1, cap))
            memo[(i, cap)] = res
            return res

        return abs(total - 2 * rec(0, total//2))