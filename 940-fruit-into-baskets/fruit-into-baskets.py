class Solution(object):
    def totalFruit(self, fruits):
        """
        :type fruits: List[int]
        :rtype: int
        """
        l,total,res=0,0,0
        basket={}
        for r in range(len(fruits)):
            basket[fruits[r]]=basket.get(fruits[r],0)+1
            
            while len(basket)>2:
                basket[fruits[l]]-=1
                
                if basket[fruits[l]]==0:
                    basket.pop(fruits[l])
                l+=1
            res=max(res,r-l+1)
        return res