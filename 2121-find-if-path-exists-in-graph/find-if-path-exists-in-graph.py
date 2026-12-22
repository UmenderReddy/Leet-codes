class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        adj=[[] for i in range(n)]
        for s,d in edges:
            adj[s].append(d)
            adj[d].append(s)
        q=[source]
        visited=set()
        while q:
            curr=q.pop(0)
            if curr==destination:
                return True
            for nei in adj[curr]:
                if nei==destination:
                    return True
                if nei not in visited:
                    q.append(nei)
                    visited.add(nei)
        return False