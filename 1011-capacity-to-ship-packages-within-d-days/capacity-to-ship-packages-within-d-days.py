class Solution:
    def shipWithinDays(self, w: list[int], days: int) -> int:
        left=max(w)
        right=sum(w)
        while left<=right:
            mid=left+(right-left)//2
            tot=0
            day_count=1
            for i in w:
                if tot+i>mid:
                    day_count+=1
                    tot=0
                tot+=i
            if day_count<=days:
                right=mid-1
            else:
                left=mid+1
        return left
