class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows=len(grid)
        columns=len(grid[0])
        grid_copy=deepcopy(grid)
        fresh_count=0
        q=deque()
        
        for r in range(rows):
            for c in range(columns):
                if grid_copy[r][c]==2:
                    q.append((r,c))
                elif grid_copy[r][c]==1:
                    fresh_count+=1
        minutes=0
        directions =[(1,0),(-1,0),(0,1),(0,-1)]

        while q and fresh_count>0:
            for i in range(len(q)):
                y,x=q.popleft()

                for dy,dx in directions:
                    ny=y+dy
                    nx=x+dx

                    if 0<=ny<rows and 0<=nx<columns:
                        if grid_copy[ny][nx]==1:
                            grid_copy[ny][nx]=2
                            fresh_count-=1
                            q.append((ny,nx))
            minutes+=1
        
        if fresh_count>0:
            return -1
        
        return minutes




        
        

                    

        