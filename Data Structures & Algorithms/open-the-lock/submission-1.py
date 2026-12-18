class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        q = deque()
        q.append("0000")
        deadends = set(deadends)
        visited = set("0000")
        res = 0
        
        if "0000" in deadends:
            return -1
            
        while q:
            for _ in range(len(q)):
                curr_code = q.popleft()

                if curr_code == target:
                    return res

                for i in range(4):
                    new_code = list(curr_code)
                    new_code[i] = str((int(new_code[i]) + 1) % 10)
                    new_code = "".join(new_code)
                    if new_code not in visited and new_code not in deadends:
                        q.append(new_code)
                        visited.add(new_code)

                    new_code = list(curr_code)
                    new_code[i] = str((int(new_code[i]) - 1) % 10)
                    new_code = "".join(new_code)
                    if new_code not in visited and new_code not in deadends:
                        q.append(new_code)
                        visited.add(new_code)
            res+=1

        return -1        




                
        

# from 0000, I can go to the following in one turn
# - 0001, 0009, 0010, 0090, 0100, 0900, 1000, 9000
# from each of these codes, we can figure out the next list of codes we can go it.
# at each level, if any code is in deadend, we do not explore that path further
# perform bfs starting from 0000. bfs guarentees that the when we reach target, it will be the minimum 