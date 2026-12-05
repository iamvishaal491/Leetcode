class Solution:
    def longestSubarray(self, nums, limit):
        maxq,minq=deque(),deque()
        l=ans=0
        for r,v in enumerate(nums):
            while maxq and nums[maxq[-1]]<=v:maxq.pop()
            while minq and nums[minq[-1]]>=v:minq.pop()
            maxq.append(r)
            minq.append(r)
            while nums[maxq[0]]-nums[minq[0]]>limit:
                l += 1
                if maxq[0]<l:maxq.popleft()
                if minq[0]<l:minq.popleft()
            ans=max(ans,r-l+1)
        return ans