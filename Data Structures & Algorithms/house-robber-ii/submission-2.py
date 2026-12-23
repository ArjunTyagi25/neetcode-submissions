class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        memo = {}
        if n == 1:
            return nums[0]
            
        def rec(i, last_house_to_rob):
            if i > last_house_to_rob :
                return 0

            if (i, last_house_to_rob) in memo:
                return memo[(i, last_house_to_rob)]

            res = max(nums[i] + rec(i+2, last_house_to_rob), rec(i+1, last_house_to_rob))
            memo[(i, last_house_to_rob)] = res
            return res

        return max(rec(0, n-2), rec(1, n-1))        
