class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_area=0
        area=0
        n=len(height)
        left=0
        length=0
        right=n-1
        while left<right:
            length=min(height[left], height[right])
            area=length*(right-left)
            if area>max_area:
                max_area=area
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return max_area
            