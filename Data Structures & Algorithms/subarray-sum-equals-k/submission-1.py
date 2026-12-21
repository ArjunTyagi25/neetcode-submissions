class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSumCounts = { 0 : 1 }
        prefixAtj = 0
        res = 0

        for j in range(len(nums)):
            prefixAtj += nums[j]

            if prefixAtj - k in prefixSumCounts:
                res += prefixSumCounts[prefixAtj - k]

            prefixSumCounts[prefixAtj] = 1 + prefixSumCounts.get(prefixAtj, 0)

        return res

        

# [2, -1, 1, 2]
# [2,  1, 2, 4]
# sum[i:j] = prefix[j] - prefix[i-1] i.e., sum of array from i to j (both inclusive) is prefix sum at j minus prefix sum at i-1
# k = prefix[i] - prefix[j-1] -> prefix[j-1] = prefix[i] - k
        