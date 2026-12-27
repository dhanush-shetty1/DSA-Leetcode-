class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        if image[sr][sc]==color:
            return image
        rows=len(image)
        columns=len(image[0])
        grid=deepcopy(image)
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

                    if 0<=nr<rows and 0<=nc<columns:
                        if grid[nr][nc]==image[sr][sc]:
                            grid[nr][nc]=color
                            q.append((nr,nc))
        
        return grid


        