class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l=0
        total=sum(nums[:k])
        res=total
        for r in range(k,len(nums)):
            total+=nums[r]
            total-=nums[r-k]
    
            res=max(res,total)
        return float(res/k)