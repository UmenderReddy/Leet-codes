class Solution(object):
    def maxProfit(self, prices):
        
        maxprofit=0
        minprice=prices[0]
        for i in prices:
            minprice=min(minprice,i)
            maxprofit=max(maxprofit,i-minprice)
        return maxprofit