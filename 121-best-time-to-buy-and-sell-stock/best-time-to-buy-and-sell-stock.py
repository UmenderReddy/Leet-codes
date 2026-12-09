class Solution(object):
    def maxProfit(self, prices):
        
        maxprofit=0
        minprice=prices[0]
        for price in prices:
            if price<minprice:
                minprice=price
            elif price-minprice>maxprofit:
                maxprofit=price-minprice
        return maxprofit