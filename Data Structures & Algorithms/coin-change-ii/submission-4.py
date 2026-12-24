class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}
        def rec(i, remaining_amount):
            if remaining_amount == 0:
                return 1
            if i == len(coins) or remaining_amount < 0:
                return 0

            if (i, remaining_amount) in memo:
                return memo[(i, remaining_amount)]

            res = rec(i, remaining_amount - coins[i]) + rec(i+1, remaining_amount)
            memo[(i, remaining_amount)] = res
            return res

        return rec(0, amount)
        