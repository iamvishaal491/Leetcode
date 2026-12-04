class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        l=0
        d={}
        s=0
        m=0
        for r in range(len(nums)):
            d[nums[r]]=d.get(nums[r],0)+1
            s+=nums[r]
            if r-l+1==k:
                if len(d)==k:
                    if s>m:
                        m=s
                d[nums[l]]-=1
                if d[nums[l]]==0:
                    del d[nums[l]]
                s-=nums[l]
                l+=1
        return m
        


