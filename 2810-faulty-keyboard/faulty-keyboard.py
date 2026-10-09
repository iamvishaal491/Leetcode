class Solution:
    def finalString(self, s: str) -> str:
        k=""
        for i in s:
            if i!="i":
                k+=i
            else:
                k=k[::-1]
        return k
        