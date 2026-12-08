class Solution:
    def validPath(self, n: int, edges: list[list[int]], s: int, destination: int) -> bool:
       
        g=[[] for p in range(n)]
        for u,v in edges:
            g[u].append(v)
            g[v].append(u)
        v=set()
        q=[]
        v.add(s)
        q.append(s)
        while(q):
            m=q.pop()
            if m==destination:
                return True
                
            for p in g[m]:
                if p not in v:
                    v.add(p)
                    q.append(p)
    
        return False
