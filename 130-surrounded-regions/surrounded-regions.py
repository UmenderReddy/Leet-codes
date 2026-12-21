class Solution:
    def solve(self, board: list[list[str]]) -> None:
        row,col=len(board),len(board[0])
        def dfs(r,c):
            if -1 in (r,c) or r==row or c==col or board[r][c]!="O":
                return
            board[r][c]="K"
            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)
            dfs(r,c+1)
        for i in range(row):
            dfs(i,0)
            dfs(i,col-1)
        for j in range(col):
            dfs(0,j)
            dfs(row-1,j)
        for i in range(row):
            for j in range(col):
                if board[i][j]=="K":
                   board[i][j]="O"
                elif board[i][j]=="O":
                    board[i][j]="X"
        