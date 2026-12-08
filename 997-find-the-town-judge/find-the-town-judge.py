class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        d=[0]*(n+1)
        for u,v in trust:
            d[u]=d[u]-1
            d[v]=d[v]+1
        for p in range(1,len(d)):
            if d[p]==n-1:
                return p      
        return -1
        