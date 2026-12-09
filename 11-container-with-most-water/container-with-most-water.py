class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        m=0
        l=0
        r=len(height)-1
        while l<r:
            h=min(height[l],height[r])
            width=r-l
            m=max(m,h*width)
            if height[l] < height[r]:
                l+=1
            else:
                r-=1
        return m
