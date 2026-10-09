class Solution:
    def isGood(self, nums: List[int]) -> bool:
        d={}
        val=max(nums)
        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]]=1
            else:
                d[nums[i]]+=1
        if d[val]==2 and len(d)==val:
            for i in range(1, val):
                if i not in d or d[i]!=1:
                    return False
            return True
        return False
        
        
        