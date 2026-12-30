class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}
        def rec(i, bought):
            if i == len(prices):
                return 0
            if (i, bought) in memo:
                return memo[(i, bought)]

            res_1, res_2 = 0, 0
            # If bought, I can either sell today or skip today
            if bought:
                res_1 = max(prices[i] + rec(i+1, False), rec(i+1, True))
            # If not bought, I can either buy today, skip today
            else:
                res_2 = max(-prices[i] + rec(i+1, True), rec(i+1, False))
            res = max(res_1, res_2)
            memo[(i, bought)] = res

            return res

        return rec(0, False)
