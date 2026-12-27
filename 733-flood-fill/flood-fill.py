class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        rows=len(image)
        columns=len(image[0])
        grid=deepcopy(image)
        reference=image[sr][sc]
        grid[sr][sc]=color
        q=deque()
        q.append((sr,sc))

        directions=[(1,0),(-1,0),(0,1),(0,-1)]
        while q:
            for i in range(len(q)):
                r,c=q.popleft()
                for dr,dc in directions:
                    nr=r+dr
                    nc=c+dc
                    if nr==rows or nr<0 or nc==columns or nc<0 or reference==color:
                        continue
                    if grid[nr][nc]==reference:
                        grid[nr][nc]=color
                        q.append((nr,nc))
        
        return grid


        