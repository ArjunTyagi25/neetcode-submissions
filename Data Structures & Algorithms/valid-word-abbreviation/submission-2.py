class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i, j = 0, 0

        while i < len(word) and j < len(abbr):
            if i < len(word) and j < len(abbr) and word[i] == abbr[j]:
                i += 1
                j += 1
            elif j < len(abbr) and abbr[j].isnumeric():
                if abbr[j] == "0":
                    return False
                num = ""
                while j < len(abbr) and abbr[j].isnumeric():
                    num += abbr[j]
                    j += 1
                num = int(num)

                for _ in range(num):
                    i += 1
            else:
                return False

        return i == len(word) and j == len(abbr)

            