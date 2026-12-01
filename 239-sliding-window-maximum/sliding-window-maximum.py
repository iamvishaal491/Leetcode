class Solution:
    def maxSlidingWindow(self, a: list[int], k: int) -> list[int]:
        dq=deque()
        res=[]
        l=0
        for r in range(len(a)):
            while(dq and a[dq[-1]]<a[r]):
                dq.pop()
            dq.append(r)
            if (dq[0]<l):
                dq.popleft()
            if (r-l+1==k):
                d=a[dq[0]]
                res.append(d)
                l+=1
        return res


        