class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        if sum(gas)<sum(cost):
            return -1
        ans=0
        rem=0
        for i in range(len(gas)):
            rem+=gas[i]-cost[i]
            if rem<0:
                ans=i+1
                rem=0
        return ans