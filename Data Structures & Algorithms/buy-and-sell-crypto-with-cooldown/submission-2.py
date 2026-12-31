class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}
        def rec(i, bought):
            if i >= len(prices):
                return 0
            if (i, bought) in memo:
                return memo[(i, bought)]

            # If already holding a share, either sell it and skip tomorrow or do nothing
            res_1, res_2 = 0, 0
            if bought:
                res_1 = max(prices[i] + rec(i+2, False), rec(i+1, True))
            else:
                res_2 = max(-prices[i] + rec(i+1, True), rec(i+1, False))
            res = max(res_1, res_2)
            memo[(i, bought)] = res

            return res

        return rec(0, False)


