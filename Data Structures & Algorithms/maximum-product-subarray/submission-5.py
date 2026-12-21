class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        memo = {}
        def rec(i):
            if i == 0:
                return [nums[i], nums[i]]
            
            if i in memo:
                return memo[i]

            prevMax, prevMin = rec(i-1)
            cand = (nums[i], nums[i] * prevMax, nums[i] * prevMin)
            memo[i] = max(cand), min(cand)
            return max(cand), min(cand)

        res = float('-inf')
        # O(n) time complexity for the for loop
        for i in range(len(nums)):
            r1, r2 = rec(i)
            res = max(res, r1, r2)

        return res