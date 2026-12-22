class Solution(object):
    def maxAreaOfIsland(self, grid):
        row=len(grid)
        col=len(grid[0])
        ans=0
        def dfs(r,c):
            if -1 in (r,c) or r==row or c==col or grid[r][c]!=1:
                return 0
            grid[r][c]=0
            return (1+
                    dfs(r-1,c)+
                    dfs(r+1,c)+
                    dfs(r,c-1)+
                    dfs(r,c+1))
        for i in range(row):
                for j in range(col):
                    if grid[i][j]==1:
                        ans=max(ans,dfs(i,j))
        return ans