class Solution:
    def diagonalPrime(self, nums: List[List[int]]) -> int:
        result = []
        max_num = 0
        for i in range(len(nums)):
            result.append(nums[i][i])
            result.append(nums[i][len(nums)-i-1])
        result=sorted(result,reverse=True)
        for res in result:
            flag=True
            for r in range(2,int(res**0.5)+1):
                if res%r==0:
                    flag=False
                    break
            if res>1 and flag==True:
                max_num=res
                break
        return max_num