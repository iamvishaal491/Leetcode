class Solution:
    def minWindow(self, s: str, t: str) -> str:
        d1={}
        for p in t:
            if p not in d1:
                d1[p]=1
            else:
                d1[p]+=1
        req=len(d1)
        form=0
        ml=float("inf")
        st=0
        l=0
        d2={}
        for r in range(len(s)):
            if s[r] not in d2:
                d2[s[r]]=1
            else:
                d2[s[r]]+=1
            if s[r] in d1 and d1[s[r]]==d2[s[r]]:
                form+=1
            while form==req:
                if r-l+1<ml:
                    ml=r-l+1
                    st=l
                rc=s[l]
                d2[rc]-=1
                if rc in d1 and d2[rc]<d1[rc]:
                    form-=1
                l+=1
        return "" if ml==float("inf") else s[st:st+ml]

        