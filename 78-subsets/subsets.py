class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res=[]
        def backtrack(i,path):
            if i==len(nums):
                res.append(path[:])
                return
            path.append(nums[i])
            backtrack(i+1,path)
            path.pop()
            backtrack(i+1,path)
        backtrack(0,[])
        return res
        