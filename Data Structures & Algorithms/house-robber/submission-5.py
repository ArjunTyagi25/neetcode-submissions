class Solution:
    def rob(self, nums: List[int]) -> int:
        next_house = nums[-1]
        next_to_next_house = 0
        res = next_house

        for i in range(len(nums) - 2, -1, -1):
            res = max(nums[i] + next_to_next_house, next_house)
            next_house, next_to_next_house = res, next_house

        return res
