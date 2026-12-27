class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        L, R = 0, len(nums)
        while L<R:
            M = (L+R)//2

            if nums[M] >= target:
                R = M
            else:
                L = M+1

        if not 0<=L<len(nums) or nums[L] != target:
            return [-1, -1]

        first = L
        L, R = first, len(nums)
        while L<R:
            M = (L+R)//2

            if nums[M] > target:
                R = M
            else:
                L = M + 1

        return [first, L-1]