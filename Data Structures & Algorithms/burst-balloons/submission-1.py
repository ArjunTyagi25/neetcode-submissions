class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]
        memo = {}

        def rec(L, R):
            if R == L+1:
                return 0
            if (L,R) in memo:
                return memo[(L,R)]

            res = 0
            for k in range(L+1, R):
                res = max(res, rec(L,k) + nums[L] * nums[k] * nums[R] + rec(k,R))
            memo[(L,R)] = res
            
            return res

        return rec(0, len(nums)-1)

# rec(L,R) returns the maximum total for busting all balloons between L and R. 
# res = rec(L,k) + nums[L] * nums[k] * nums[R] + rec(k,R)