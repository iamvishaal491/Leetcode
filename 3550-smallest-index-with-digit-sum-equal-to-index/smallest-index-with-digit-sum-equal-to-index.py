class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        ans=float('inf')
        for i in range(len(nums)):
            m=0
            n=nums[i]
            while n>0:
                m+=n%10
                n=n//10
            if m==i:
                ans=min(ans,i)
        return -1 if ans==float('inf') else ans
        