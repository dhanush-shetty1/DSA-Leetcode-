class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        ans=float('inf')
        curr=0
        left=0

        for right in range(len(nums)):
            curr+=nums[right]
            while curr>=target:
                ans=min(ans,right-left+1)
                curr-=nums[left]
                left+=1
        
        return ans if ans!=float('inf') else 0

        