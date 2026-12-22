class Solution(object):
    def rob(self, nums):
        r1=0
        r2=0
        res=r2
        for i in nums:
            res=max(i+r1,r2)
            r1=r2
            r2=res
        return res