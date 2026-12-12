class Solution:
    def canSeePersonsCount(self, h: list[int]) -> list[int]:
        r=[0]*len(h)
        s=[]
        for i in range(len(h)-1,-1,-1):
            while s and h[s[-1]]<h[i]:
                r[i]+=1
                s.pop()
            if s:r[i]+=1
            s.append(i)
        return r






        