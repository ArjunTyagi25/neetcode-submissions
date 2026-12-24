class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {}
        def rec(i, runningSum):
            if i == len(nums) and runningSum == target:
                return True
            if i == len(nums):
                return False

            if (i, runningSum) in memo:
                return memo[(i, runningSum)]

            res = rec(i+1, runningSum + nums[i]) + rec(i+1, runningSum - nums[i])
            memo[(i, runningSum)] = res
            return res

        return rec(0, 0)