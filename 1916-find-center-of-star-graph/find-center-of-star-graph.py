class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        adj=[[] for _ in range(len(edges)+2)]

        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        n=len(adj)
        
        for i in range(len(adj)):
            if len(adj[i])==len(adj)-2:
                return i
        
        