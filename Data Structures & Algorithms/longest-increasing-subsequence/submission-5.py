class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}
        def rec(i, prev_index):
            if i == len(nums):
                return 0
            if (i, prev_index) in memo:
                return memo[(i, prev_index)]
            res = rec(i+1, prev_index)
            if prev_index == -1 or nums[prev_index] < nums[i]:
                res = max(res, 1 + rec(i+1, i))
            memo[(i, prev_index)] = res
            
            return res

        return rec(0, -1)
