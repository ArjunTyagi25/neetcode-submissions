class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        envelopes.sort(key = lambda x : (x[0], -x[1]))
        tail = []

        for w, h in envelopes:
            L, R = 0, len(tail)
            while L<R:
                M = (L+R)//2

                if tail[M] >= h:
                    R = M
                else:
                    L = M + 1

            if L == len(tail):
                tail.append(h)
            else:
                tail[L] = h

        return len(tail)
        