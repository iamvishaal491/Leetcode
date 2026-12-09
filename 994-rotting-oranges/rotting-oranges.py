class Solution:
    def orangesRotting(self, g: list[list[int]]) -> int:
        f=0
        r=len(g)
        col=len(g[0])
        q=[]
        c=0
        for i in range(len(g)):
            for j in range(len(g[i])):
                if g[i][j]==1:
                    f+=1
                elif g[i][j]==2:
                    q.append((i,j))
        t=[(-1,0),(1,0),(0,-1),(0,1)]
        while(q and f>0):
            c+=1
            for p in range(len(q)):
                i,j=q.pop(0)
                for di,dj in t:
                    ni=i+di
                    nj=j+dj
                    if(0<=ni<r and 0<=nj<col ):
                        if g[ni][nj]==1:
                            g[ni][nj]=2
                            f-=1
                            q.append((ni,nj))     
        return c if f == 0 else -1

        



