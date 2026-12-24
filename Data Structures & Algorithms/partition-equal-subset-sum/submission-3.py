class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total%2 != 0:
            return False
        target = total/2
        memo = {}

        def rec(i, subset_1_sum):
            nonlocal target
            if i == len(nums) and subset_1_sum == target:
                return True
            if i == len(nums):
                return False

            if (i, subset_1_sum) in memo:
                return memo[(i, subset_1_sum)]

            res = rec(i+1, subset_1_sum + nums[i]) or rec(i+1, subset_1_sum)
            memo[(i, subset_1_sum)] = res
            return res

        return rec(0, 0)
            



        