class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        nums.sort(reverse=True)
        if sum(nums) % k != 0:
            return False
        per_sumset_sum = sum(nums)//k
        subset_sum = [0] * k
        memo = {}

        def rec(i):
            if i == len(nums):
                for j in range(k):
                    if subset_sum[j] != per_sumset_sum:
                        return False
                return True
            if (i, tuple(sorted(subset_sum))) in memo:
                return memo[(i, tuple(sorted(subset_sum)))]

            res = False
            tried = set()
            for j in range(k):
                if subset_sum[j] in tried:
                    continue
                tried.add(subset_sum[j])
                if subset_sum[j] + nums[i] <= per_sumset_sum:
                    subset_sum[j] += nums[i]
                    if rec(i+1):
                        memo[(i, tuple(sorted(subset_sum)))] = True
                        return True
                    subset_sum[j] -= nums[i]
            memo[(i, tuple(sorted(subset_sum)))] = res

            return res

        return rec(0)

