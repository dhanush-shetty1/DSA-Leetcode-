class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        rows=len(mat)
        columns=len(mat[0])
        visited=[[0]*columns for _ in range(rows)]
        distance=[[0]*columns for _ in range(rows)]
        q=deque()
        
        for r in range(rows):
            for c in range(columns):
                if mat[r][c]==0:
                    q.append((r,c,0))
                    visited[r][c]=1
        
        directions=((1,0),(-1,0),(0,1),(0,-1))
        while q:
            r,c,d=q.popleft()

            for dr,dc in directions:
                nr=r+dr
                nc=c+dc

                if 0<=nr<rows and 0<=nc<columns and visited[nr][nc]==0 and mat[nr][nc]==1:
                    visited[nr][nc]=1
                    distance[nr][nc]=d+1
                    q.append((nr,nc,d+1))
        
        return distance
                    


            



        