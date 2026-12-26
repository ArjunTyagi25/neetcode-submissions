class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        # For each string, count and store the number of 0s and 1s in it
        freq = []
        for s in strs:
            zeroes, ones = 0, 0
            for c in s:
                if c == "0":
                    zeroes += 1
                elif c == "1":
                    ones += 1
            
            freq.append((zeroes, ones))

        memo = {}
        def rec(i, remaining_m, remaining_n):
            if i == len(strs):
                return 0

            if (i, remaining_m, remaining_n) in memo:
                return memo[(i, remaining_m, remaining_n)]

            res = rec(i+1, remaining_m, remaining_n)
            if freq[i][0] <= remaining_m and freq[i][1] <= remaining_n:
                res = max(res, 1 + rec(i+1, remaining_m - freq[i][0], remaining_n - freq[i][1]))
            memo[(i, remaining_m, remaining_n)] = res
            return res

        return rec(0, m, n)