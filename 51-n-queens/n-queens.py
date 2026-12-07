class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        res=[]
        l=[["."]*n for p in range(n)]
        rows,cols,pos,neg=set(),set(),set(),set()       
        def bt(i):
            if i==n:
                res.append(["".join(p) for p in l])  
                return
            for j in range(n):
                if i in rows or j in cols or i+j in pos or i-j in neg:
                    continue
                l[i][j]="Q"
                rows.add(i)
                cols.add(j)
                pos.add(i+j)
                neg.add(i-j)
                bt(i+1)
                l[i][j]="."
                rows.remove(i)
                cols.remove(j)
                pos.remove(i+j)
                neg.remove(i-j)

        bt(0)
        return res
