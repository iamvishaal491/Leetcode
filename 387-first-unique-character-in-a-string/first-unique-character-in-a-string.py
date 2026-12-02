class Solution:
    def firstUniqChar(self, s: str) -> int:
        d={}
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i,j in d.items():
            if j==1:
                c=0
                for k in s:
                    if k!=i:
                        c+=1
                    else:
                        return c
                    

            
        return -1
        