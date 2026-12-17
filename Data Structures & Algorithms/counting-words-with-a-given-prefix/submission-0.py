class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        res = 0

        for i in range(len(words)):
            if len(words[i]) >= len(pref):
                is_equal = True
                for j in range(len(pref)):
                    if words[i][j] != pref[j]:
                        is_equal = False
                        break

                if is_equal:
                    res += 1

        return res
