class Solution:
    def canFinish(self, n: int, adj: list[list[int]]) -> bool:
        d=[0]*n
        q=[[] for i in range(n)]
        for i,j in adj:
            q[j].append(i)
            d[i]+=1
        adj=q
        q=[]
        c=0
        for i in range(n):
            if d[i]==0:
                q.append(i)
        while q:
            node=q.pop()
            c+=1
            for p in adj[node]:
                d[p]-=1
                if d[p]==0:
                    q.append(p)
        if c==n:
            return True
        else:
            return False
