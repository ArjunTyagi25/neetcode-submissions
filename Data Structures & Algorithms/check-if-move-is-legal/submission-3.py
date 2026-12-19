class Solution:
    def checkMove(self, board: List[List[str]], rMove: int, cMove: int, color: str) -> bool:
        if board[rMove][cMove] != ".":
            return False

        for dr,dc in [[-1,0], [-1,1], [0,1], [1,1], [1,0], [1,-1], [0,-1], [-1,-1]]:
            r, c = rMove + dr, cMove + dc
            # Two stages:
            # 1: encountered one or more pieces of opposite color
            # 2: encountered piece of same color as mine after piece of opposite color
            stage = 1
            while (0 <= r and r <= 7) and (0<=c and c <= 7):
                if stage == 1:
                    if color == "W" and board[r][c] == "B":
                        stage = 2
                    elif color == "B" and board[r][c] == "W":
                        stage = 2
                    else:
                        break
                elif stage == 2:
                    if board[r][c] != color and board[r][c] != ".":
                        stage = 2
                    elif board[r][c] == color:
                        return True
                    else:
                        break
                
                r += dr
                c += dc



        return False
                



        

# For each of the 8 directions:
# - Check if I am at the end of the line by checking if the opposite direction is an empty place
# - Then you need to check two things:
#   - Have I encountered a piece of opposite color? 
#   - Once I have encountered a piece of oppposite color, I need to encounter a piece of my color before reaching the end
#   - If I do, return True. Otherwise, continue to next direction.
# - Return False at the end
