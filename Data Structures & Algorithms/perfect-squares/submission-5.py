class Solution:
    def numSquares(self, n: int) -> int:
        memo = {}
        def rec(remaining_number):
            if remaining_number == 0:
                return 0
            if remaining_number < 0:
                return float('inf')

            if remaining_number in memo:
                return memo[remaining_number]

            upper_bound = int(math.sqrt(remaining_number))
            res = float('inf')
            for i in range(1, upper_bound+1):
                res = min(res, rec(remaining_number - i*i))

            memo[remaining_number] = 1 + res
            return memo[remaining_number]

        return rec(n)
        