class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        memo = {}
        def rec(remaining_target):
            if remaining_target == 0:
                return 1
            if remaining_target < 0:
                return 0

            if remaining_target in memo:
                return memo[remaining_target]

            res = 0
            for num in nums:
                res += rec(remaining_target - num)
            memo[remaining_target] = res
            return res

        return rec(target)