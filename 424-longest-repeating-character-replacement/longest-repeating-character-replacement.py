class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left=0
        max_freq=0
        ans=0
        d={}

        for r in range(0,len(s)):
            if s[r] not in d:
                d[s[r]]=1
            else:
                d[s[r]]+=1
            
            max_freq=max(max_freq,d[s[r]])

            while (r-left+1)-max_freq>k:
                d[s[left]]-=1
                if d[s[left]]==0:
                    del d[s[left]]
                left+=1
            ans=max(ans,r-left+1)
        return ans


        
        