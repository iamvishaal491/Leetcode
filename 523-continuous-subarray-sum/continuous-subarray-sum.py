class Solution:
    def checkSubarraySum(self, l: list[int], k: int) -> bool:
        d={0:-1}
        s=0
        for p in range(len(l)):
            s=s+l[p]
            rem=s%k
            if rem in d:
                if (p-d[rem]>=2):
                    return True
            else:
                d[rem]=p
        return False
        