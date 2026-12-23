class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        wordDict = set(wordDict)
        memo = {}
        def rec(i, currWord):
            if i == len(s):
                if not currWord:
                    return True
                elif currWord in wordDict:
                    return True
                else:
                    return False

            if (i, currWord) in memo:
                return memo[(i, currWord)]

            res_1 = False
            if currWord in wordDict:
                res_1 = rec(i+1, s[i])
            res_2 = rec(i+1, currWord + s[i])
            memo[(i, currWord)] = res_1 or res_2

            return memo[(i, currWord)]

        return rec(0, "")
        