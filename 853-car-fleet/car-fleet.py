class Solution:
    def carFleet(self, target: int, pos: list[int], spd: list[int]) -> int:
        r=[]
        stk=[]
        for i in range(len(pos)):
            r.append((pos[i],(target-pos[i])/spd[i]))
        r.sort(reverse=True)
        for i,j in r:
            if not stk or j>stk[-1]:
                stk.append(j)
        return len(stk)






        
            
        