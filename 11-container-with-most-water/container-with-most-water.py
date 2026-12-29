class Solution:
    def maxArea(self, height: list[int]) -> int:
        ans=0
        curr=0
        left=0
        right=len(height)-1

        while left<right:
            h=min(height[left],height[right])
            curr=h*(right-left)
            ans=max(ans,curr)

            if height[left]>height[right]:
                right-=1
            else:
                left+=1
        
        return ans